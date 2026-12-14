"""Conversation-local notes and a read-only tool reference for the banking agent."""

import json
from pathlib import Path
from typing import Literal

from tau2.environment.toolkit import ToolType, is_tool


NOTE_POLICY = """## Decision notes and tool reference

Use the notes for consequential recommendations and operations. Maintain them as evidence and customer preferences arrive.

- Record the customer's objective and current scope with record_customer_goal. Separate known constraints from unresolved material facts or preferences.
- Use record_candidate to retain comparable alternatives. Record eligibility, the components that contribute to the customer's objective, the resulting comparison, and evidence. Reuse the same key when revising an option.
- Use record_submission_plan for the current batch. Identify the selected candidate keys, exact actions and who will execute each one. Put later actions in deferred. Use tool_wiki_read for documented operation guidance. For a tool-bound value, prefer a schema-defined value or the exact value in a verified tool result for the matching entity and field. Keep that value distinct from its display label.
- Immediately before issuing a write or asking the customer to perform one, call review_decision_notes and check the current objective, the alternatives, and the exact current actions together. Clarify material uncertainty, revise a stale or inconsistent plan, and review again before proceeding. Send a user-performed action only with the confirmed item and the verified argument value in the handoff.

Use tool_wiki_read with tool-index.md to find operation guides. The tool reference describes execution and argument evidence. Use the bank Wiki and originals for policy and eligibility. Keep notes factual and concise. Record only information needed for the decision.
"""

TOOL_WIKI_BUILD = Path(__file__).resolve().parents[2] / "builds/dsh-tool-wiki-internal"
TOOL_WIKI_DIR = TOOL_WIKI_BUILD / "workspace/wiki"
DECISION_TOOLS = frozenset({
    "record_customer_goal", "record_candidate", "record_submission_plan",
    "review_decision_notes", "tool_wiki_read",
})


def with_decision_support(base_toolkit, tool_wiki=TOOL_WIKI_DIR):
    pages = {path.name: path.read_text() for path in sorted(tool_wiki.glob("*.md"))}
    if "tool-index.md" not in pages:
        raise ValueError("Missing tool Wiki index")

    class DecisionSupportTools(base_toolkit):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._customer_goal = None
            self._candidates = {}
            self._submission_plan = None
            self._decision_revision = 0
            self._plan_revision = None

        @staticmethod
        def _json(data):
            return json.dumps(data, ensure_ascii=False)

        @is_tool(ToolType.THINK, mutates_state=False)
        def record_customer_goal(
            self, objective: str, confirmed_constraints: list[str], unresolved: list[str],
        ) -> str:
            """Update the current customer objective and scope of the decision.

            Args:
                objective: The customer's criterion, including whose outcomes to optimize.
                confirmed_constraints: Known requirements and confirmed scope for the current conversation.
                unresolved: Material questions whose answers could change the decision. Empty if none.
            """
            if not objective.strip():
                return self._json({"error": "An objective is required."})
            goal = dict(objective=objective, confirmed_constraints=confirmed_constraints, unresolved=unresolved)
            if goal != self._customer_goal:
                self._customer_goal = goal
                self._decision_revision += 1
            return self._json({"customer_goal": goal, "revision": self._decision_revision})

        @is_tool(ToolType.THINK, mutates_state=False)
        def record_candidate(
            self, key: str, subject: str, option: str,
            eligibility: Literal["eligible", "ineligible", "unknown"],
            components: list[str], comparison: str, evidence: list[str],
        ) -> str:
            """Record or revise a candidate and its standing under the customer objective.

            Args:
                key: Stable local identifier for this subject and option.
                subject: The person, item, or decision slot being considered.
                option: The product or action being compared.
                eligibility: Whether the candidate meets the currently known conditions.
                components: Relevant values and conditions, with units and whose outcome each describes.
                comparison: Total, rank or qualitative tradeoff expressed on the customer's objective.
                evidence: Tool responses, source references, or customer statements supporting these facts.
            """
            key = key.strip()
            if not key or not subject.strip() or not option.strip():
                return self._json({"error": "Candidate key, subject and option are required."})
            entry = dict(subject=subject, option=option, eligibility=eligibility,
                         components=components, comparison=comparison, evidence=evidence)
            if self._candidates.get(key) != entry:
                self._candidates[key] = entry
                self._decision_revision += 1
            return self._json({"key": key, "candidate": entry, "revision": self._decision_revision})

        @is_tool(ToolType.THINK, mutates_state=False)
        def record_submission_plan(
            self, candidate_keys: list[str], actions: list[str], deferred: list[str],
        ) -> str:
            """Record the actions intended for the current batch separately from deferred actions.

            Args:
                candidate_keys: Selected candidate keys. Empty for operations with no alternatives.
                actions: Actions for this batch, with actor, target, and exact tool arguments if applicable.
                deferred: Related actions explicitly outside the current batch.
            """
            missing = list(dict.fromkeys(key for key in candidate_keys if key not in self._candidates))
            if missing or not actions or any(not action.strip() for action in actions):
                return self._json({"error": "Record the selected candidates and specify current actions.",
                                   "unknown_candidate_keys": missing})
            self._submission_plan = dict(candidate_keys=candidate_keys, actions=actions, deferred=deferred)
            self._plan_revision = self._decision_revision
            return self._json({"submission_plan": self._submission_plan, "revision": self._plan_revision})

        @is_tool(ToolType.THINK, mutates_state=False)
        def review_decision_notes(self) -> str:
            """Return the notes and flag missing or stale information before a write or handoff."""
            issues = []
            if self._customer_goal is None:
                issues.append("Customer objective and scope are missing.")
            elif self._customer_goal["unresolved"]:
                issues.append("The customer goal still lists unresolved material questions.")
            plan = self._submission_plan
            if plan is None:
                issues.append("The current submission plan is missing.")
            else:
                if self._plan_revision != self._decision_revision:
                    issues.append("The goal or candidates changed after the current plan was recorded.")
                for key in plan["candidate_keys"]:
                    status = self._candidates[key]["eligibility"]
                    if status != "eligible":
                        issues.append(f"Selected candidate {key} has eligibility {status}.")
            return self._json({
                "customer_goal": self._customer_goal,
                "candidates": self._candidates,
                "submission_plan": plan,
                "revision": self._decision_revision,
                "plan_revision": self._plan_revision,
                "issues": issues,
                "review": "Compare the plan to the customer objective, candidate evidence, and current scope.",
            })

        @is_tool(ToolType.READ, mutates_state=False)
        def tool_wiki_read(self, page: str) -> str:
            """Read an operational reference page. Start with tool-index.md.

            Args:
                page: Exact tool reference page name from the directory.
            """
            if page not in pages:
                return self._json({"error": "Unknown tool wiki page.", "index": "tool-index.md"})
            return self._json({"path": page, "text": pages[page]})

    return DecisionSupportTools
