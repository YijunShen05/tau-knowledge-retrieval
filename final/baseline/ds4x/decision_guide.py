"""Wiki use guidance and trace-grounded customer requirements for decision support."""

import json

from tau2.data_model.message import UserMessage
from tau2.environment.toolkit import ToolType, is_tool

from decision_support import DECISION_TOOLS, with_decision_support


GROUNDED_POLICY = """## Required Wiki workflow

1. Identify the customer's task feature and the relevant product categories. Ask when an unresolved category or feature would change the rules. Treat named products as candidates until their eligibility has been checked.
2. Before comparing product-specific options, locate the general feature page for that task and category in the directory or with wiki_search, then open it with wiki_read. Establish the shared eligibility, what event any limit counts, the window, and which products or categories share it. Follow the cited original when scope is unclear or the sources differ. Search results only help locate the page.
3. Use the shared rules to check each candidate and compare the qualified options on the customer's objective. Use product pages for product-specific terms, and tool_wiki_read for the execution procedure.

## Customer requirements and execution

Use read_customer_messages when the customer provides new information. For each customer message, progressively record every distinct request, objective, constraint, preference, correction or confirmation that can change the decision with record_customer_requirements. Copy the relevant exact span, use its numbered message, preserve the structured meaning, and mark whether it was stated, confirmed, unresolved or withdrawn. Record an empty list for an utterance with no requirements. Reuse requirement keys when a new statement updates the same requirement. Keep whose outcome counts and the timeframe explicit.

Record the working objective with record_customer_goal, alternatives with record_candidate, and the current set of intended operations with record_submission_plan. Separate the overall goal and later operations from what the customer explicitly asks to do now. Reference confirmed current-scope requirements in the submission plan. If the scope for this batch is unclear, confirm it before giving execution instructions. A product preference or an overall plan alone does not establish the current batch.

Before issuing any write or instructing the customer to execute one, call review_decision_notes. Compare the exact proposed actions to the recorded customer wording, latest confirmed scope and candidate objective. Resolve flagged issues and review any changed plan. A clarification message should leave the action pending. Use the exact verified tool values for the intended entity and field in the final handoff.
"""

GROUNDED_TOOLS = DECISION_TOOLS | {"read_customer_messages", "record_customer_requirements"}


def read_customer_messages(trajectory):
    ordered = sorted(trajectory, key=lambda message: message.timestamp)
    return {
        number: message.content
        for number, message in enumerate(ordered, 1)
        if isinstance(message, UserMessage) and not message.is_tool_call() and message.content
    }


def install_trajectory_reader(batch):
    build = batch.build_orchestrator

    def build_with_reader(*args, **kwargs):
        orchestrator = build(*args, **kwargs)
        orchestrator.environment.tools.customer_messages = lambda: read_customer_messages(orchestrator.trajectory)
        return orchestrator

    batch.build_orchestrator = build_with_reader


def with_grounded_notes(base_toolkit):
    support = with_decision_support(base_toolkit)

    class GroundedDecisionSupportTools(support):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.customer_messages = lambda: {}
            self._reviewed_messages = set()
            self._requirements = {}

        @is_tool(ToolType.READ, mutates_state=False)
        def read_customer_messages(self) -> str:
            """Read exact customer messages with their trajectory numbers and review status."""
            return self._json({
                "messages": [
                    {"message_number": number, "text": text, "recorded": number in self._reviewed_messages}
                    for number, text in self.customer_messages().items()
                ],
            })

        @is_tool(ToolType.THINK, mutates_state=False)
        def record_customer_requirements(self, message_number: int, requirements: list[dict]) -> str:
            """Record the distinct decision requirements in one numbered customer message.

            Args:
                message_number: The customer's one-based trajectory number from read_customer_messages.
                requirements: Entries with key, quote, meaning, kind, and status. Use an exact quote and a stable key. Kind is objective, overall_scope, current_scope, constraint, or preference. Status is stated, confirmed, unresolved, or withdrawn. A current_scope entry can include max_actions when the customer specifies a numeric limit. Use an empty list if the message adds no requirements.
            """
            source = self.customer_messages().get(message_number)
            if source is None:
                return self._json({"error": "Read the numbered customer messages before recording requirements."})
            entries = {}
            for item in requirements:
                key, quote, meaning = (item.get(field) for field in ("key", "quote", "meaning"))
                kind, status = item.get("kind"), item.get("status")
                limit = item.get("max_actions")
                if (not all(isinstance(value, str) and value.strip() for value in (key, quote, meaning))
                        or quote not in source or key in entries
                        or kind not in ("objective", "overall_scope", "current_scope", "constraint", "preference")
                        or status not in ("stated", "confirmed", "unresolved", "withdrawn")
                        or (limit is not None and (kind != "current_scope" or type(limit) is not int or limit < 1))):
                    return self._json({"error": "Use unique keys, exact customer quotes, and valid kinds and statuses.",
                                       "message_number": message_number})
                if key in self._requirements and self._requirements[key]["message_number"] > message_number:
                    return self._json({"error": "A newer customer statement already updates this requirement.",
                                       "key": key, "message_number": message_number})
                entries[key] = dict(message_number=message_number, quote=quote, meaning=meaning,
                                    kind=kind, status=status)
                if limit is not None:
                    entries[key]["max_actions"] = limit
            if any(self._requirements.get(key) != entry for key, entry in entries.items()):
                self._requirements.update(entries)
                self._decision_revision += 1
            self._reviewed_messages.add(message_number)
            return self._json({"message_number": message_number, "requirements": entries,
                               "revision": self._decision_revision})

        @is_tool(ToolType.THINK, mutates_state=False)
        def record_submission_plan(
            self, candidate_keys: list[str], actions: list[str], deferred: list[str], scope_keys: list[str],
        ) -> str:
            """Record current confirmed operations separately from any deferred operations.

            Args:
                candidate_keys: The selected candidate keys. Empty if there is no candidate comparison.
                actions: One entry per operation to execute now, with actor, target and exact values.
                deferred: Operations outside the current batch.
                scope_keys: Keys of the confirmed current_scope requirements that authorize this batch.
            """
            if not scope_keys or any(not self._confirmed_scope(key) for key in scope_keys):
                return self._json({"error": "Link to confirmed customer requirements for the current batch.",
                                   "scope_keys": scope_keys})
            result = json.loads(super().record_submission_plan(candidate_keys, actions, deferred))
            if "submission_plan" in result:
                self._submission_plan["scope_keys"] = scope_keys
                result["submission_plan"] = self._submission_plan
            return self._json(result)

        def _confirmed_scope(self, key):
            entry = self._requirements.get(key, {})
            return entry.get("kind") == "current_scope" and entry.get("status") == "confirmed"

        @is_tool(ToolType.THINK, mutates_state=False)
        def review_decision_notes(self) -> str:
            """Review customer wording, candidate comparison and the scope of the current batch."""
            review = json.loads(super().review_decision_notes())
            review["requirements"] = self._requirements
            pending = sorted(set(self.customer_messages()) - self._reviewed_messages)
            review["unrecorded_customer_messages"] = pending
            if pending:
                review["issues"].append("Review these customer messages for new requirements before acting.")
            plan = self._submission_plan
            if plan:
                for key in plan["scope_keys"]:
                    if not self._confirmed_scope(key):
                        review["issues"].append(f"Current scope {key} is no longer confirmed.")
                    limit = self._requirements.get(key, {}).get("max_actions")
                    if limit is not None and len(plan["actions"]) > limit:
                        review["issues"].append(f"The current actions exceed the customer limit in {key}.")
            review["review"] = "Compare the customer quotes, structured objective, and exact actions in this batch."
            return self._json(review)

    return GroundedDecisionSupportTools
