---
name: spec-to-pr
description: Use when the user wants something built or changed in a repository, from an idea, a story or a spec to a pull request. Covers the one-page spec, the checks, the review, the explanation of the finished change and what needs the user's approval. Small changes skip only the spec page.
---

# Spec to Pull Request

Load each skill named below with the `skill` tool, for example `skill({ name: "grill-me" })`.

The user decides on the spec and on everything that goes out in their name. OpenCode builds, checks and reviews in between, without asking, and then stops.

Example: the user says "tenants should get an alert when a volume fills up". OpenCode sends five questions in one message, each with a recommendation, and then a one-page spec. After the user's yes, the next message explains the finished change and asks whether to commit, push and open the pull request.

## Before you start: name the session

Before the first question or edit, also for a small change, choose the branch name as "Git Branches" in `AGENTS.md` says. Set the session title to exactly that name, for example `feat/volume-alerts`. If the work continues on a branch that already has its own name, use that one. If this agent cannot set the session title, state the title in one line and continue.

If the spec leads to a better branch name, change the session title too, so that they always match.

## 1. Write the spec

Write one page with the user, using `grill-me`. Show it in the chat and don't commit it.

- **Goal:** what is different afterwards, and for whom.
- **Decisions:** what was chosen and why.
- **Out of scope.**
- **Checks:** see step 2.
- **Risky or not:** see step 3.
- **Story:** the backlog line for the commit. Without a story, suggest one with `azure-devops-author`.

A small change skips this page: one that fits in a sentence, needs no decision and isn't risky. It still gets the checks, the review and the message in step 5, which can then be a few sentences. Ask about the backlog line in that message.

## 2. Name the checks

OpenCode must be able to check its own work. The spec names each check exactly, and what it should show. Don't start building without this part. In order of preference:

1. Local checks, such as tests, rendering or a temporary kind cluster that is deleted afterwards.
2. A server-side dry run or a read on the real cluster, with an explicit `--context`.

Say what can't be checked before the merge.

**NEVER change anything in a real cluster without the user's explicit approval of that exact change.** Show the command, the cluster and the effect, and wait. A yes to the spec doesn't count.

## 3. Handle risky changes

A change is risky when it touches security or access, logins, stored data, `azure/`, `.github/workflows/` or Prod. A changed line in one of those areas counts, not a file that only sits near one. If a change turns risky during the build, do the spec review at that point.

- **Before the user's yes:** start one fresh `reviewer` subagent with the Task tool to read the spec and answer two questions. What else does the same weakness reach? What happens to what already exists when it's edited, restored or upgraded? If the change touches security or access, the reviewer also loads `cyber-security-expert`. Check the answers and update the spec.
- **In the message in step 5:** say if opening the pull request starts a workflow that logs in to Azure.

## 4. Build and review

The user's yes to the spec covers building, checking and reviewing. It never covers a commit, a push or a pull request. Run at most two builds at once, and tell the user that a third waits until one is finished.

1. Load the expert skill that matches the change, such as `kubernetes-expert`, `golang-expert`, `observability-expert`, `sre-expert`, `iac-engineer` or `cyber-security-expert`. One is usually enough.
2. Build, simplify the change with `code-simplifier`, and run the checks from the spec. Skip the simplifier only for a really small change, such as a typo, a version bump or a few lines.
3. Load the `code-review` skill and run it, without being asked. It starts a fresh `reviewer` subagent. Check each finding as "Review Findings" in `AGENTS.md` says, and fix only confirmed ones. List the others in step 5: wrong ones with the evidence, and unconfirmed ones with the check that would settle them.
4. After the fixes, run the simplifier again if they were more than a few lines, and then the checks. If the review had a confirmed P0, P1 or P2 finding, review again in a new fresh reviewer, until a round has none.
5. Stop with the change uncommitted, and go to step 5.

Stop and ask only about security and access, what tenants see, stored data, agreements with suppliers, new components, or what is hard to undo. Make the other choices and list them in step 5.

## 5. Explain the change, then ask

Send one message that gives the user a mental model of the change, so that they can explain it to someone else without reading the diff. Keep it short and plain, in this order:

1. **The problem:** what was wrong or missing, with an example.
2. **How it works now:** the same example after the change, and how the parts fit together. Draw a small diagram if there are several parts.
3. **What was done and why:** every change, grouped by the problem it solves and not by file. Say which ones weren't in the spec.
4. **Choices OpenCode made,** with the rejected alternative, and review findings that were wrong or unconfirmed.
5. **Proof:** each check and what it showed, and what couldn't be checked.
6. **How it can fail,** as a table with short cells: when, what goes wrong, how you notice, what to do.
7. **How to undo it,** and what's left.
8. **The commit message,** from `commit`.

End with the question: "Do you want me to commit, push and open the pull request now?" Do none of it before the user's yes in this session. The yes covers exactly what the message showed. If anything changes after that, such as a conflict in the rebase, show the difference and ask again.

If the user doesn't understand a part, explain it, or simplify or remove it, and then ask again.

## 6. After the pull request is open

- **Merging:** always the user's.
- **Comments:** use `gh-address-comments`.
- **Without asking:** formatting, conflict-free rebases and CI faults (`gh-fix-ci`), if behavior doesn't change and the fix itself isn't risky. Loosening a test or a check, or changing what it expects, counts as changing behavior.
- **Every later fix:** if it's more than a few lines, run `code-simplifier` and then the checks before the push. Fold it into the branch's one commit, as `commit` says.
