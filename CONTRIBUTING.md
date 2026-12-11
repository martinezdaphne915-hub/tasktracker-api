# Contributing to TaskTracker API

## Workflow (GitHub Flow)

1. Pick the top card in Ready, assign yourself, and move it to In progress.
   WIP limits: In progress 2 (one per person), Review 2.

2. Create a branch from an up-to-date main branch. Use names such as:
   - `feat/delete-task`
   - `fix/empty-title`
   - `docs/api-table`
   - `chore/release`

3. Use Conventional Commits: `type(scope): summary`.
   Types: feat, fix, docs, test, refactor, style, chore, ci, build.
   Reference the story in the commit body, for example: `Refs #1`.

4. Push your branch and open a pull request using the PR template.
   Write `Closes #<n>` and request your partner as reviewer.
   Move the card to Review.

5. The reviewer answers within the session. The author addresses every comment, then merges using "Create a merge commit" and deletes the branch. Never push directly to main.

## Definition of Done

A story is done only when every item is complete:

- [ ] Every acceptance criterion of the issue is met.
- [ ] The new behaviour is covered by automated tests.
- [ ] `make lint` and `make test` pass locally (in CI from TP4).
- [ ] The pull request is approved by the partner.
- [ ] All review conversations are resolved.
- [ ] User documentation (README) is updated when the API changes.
- [ ] Merged into main, issue closed, and card moved to Done.
