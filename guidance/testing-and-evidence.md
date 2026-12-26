# Testing and evidence

## Choose a check that could catch the failure

Name an observable outcome. For a defect, try to reproduce it before editing. A failing test first is useful when it captures the failure cheaply. For a small copy change, inspecting the rendered result may be enough.

Exercise the part of the system responsible for the claim. To check persistence, save and read through a fresh session. A test with simulated storage can still verify how the interface handles a failed save. Describe which behavior each check covered.

Start with the usual path and the transition most likely to break. Expand coverage when the change crosses a boundary, a check fails or an important question remains. Run required project checks at their usual stage. After a fix, recheck the affected behavior.

## Report what you observed

Before acting on a shared system, check the account, branch or environment relevant to the action. Afterward, inspect the resulting record or artifact. A command can succeed against the wrong target.

Match each claim to current evidence. A local test, a merged change, a deployment and a user trying the feature establish different things. If a check was blocked, say what remains unknown and finish the independent checks that still help. Claim a regression test caught the original bug only if you saw it fail for that reason.
