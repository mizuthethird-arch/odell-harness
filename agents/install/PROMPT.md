# Install prompt: paste this into an agent to install the Odell harness

Copy everything below the line into the agent, from inside the project folder.

---

Install the Odell harness into this project, enforce it, and tell me how to use it. Work in this order, without asking me anything unless a step below says to stop.

1. **Get the harness.** Clone it into a scratch folder outside this project:
   `git clone --depth 1 https://github.com/mizuthethird-arch/odell-harness.git <scratch>/odell-harness`
   If the clone is refused, stop and tell me the repository is not reachable. Do not continue from a copy you cannot verify.
2. **Pick the folder and the mode.** Install at the folder the user names: the project root for one existing project, or the workspace folder that holds several project folders. Use `new` only if that folder is empty or holds only a README. Use `existing` for any other folder. Never create a `projects/` folder for the user, and never move the user's project into the harness.
3. **Install.** From the folder you chose in step 2, run:
   `python3 <scratch>/odell-harness/agents/tools/install.py install . --mode <new|existing> --name "<project name>"`
   If it reports local changes and refuses, stop and show me the list. Do not pass `--accept-local` without my yes.
4. **Verify.** Run `python3 harness/agents/tools/install.py verify .` and fix every problem it reports. Never edit files under `harness/` by hand; the installer owns them.
5. **Test the enforcement.** Run `python3 -m unittest discover -s harness/agents/tests -q` and `python3 harness/agents/tools/graph.py lint`. Both must pass.
6. **Do not commit or push.** Leave the changes for me to review. Tell me which files are new and which existing files changed (`AGENTS.md`, `CLAUDE.md`, `.gitignore`, `README.md` if it was created).
7. **Report in at most twelve lines:** the mode you used, the verify result, the files that changed, and the four steps from `HOW-TO-USE.md` that I must follow. Then stop.

From now on, load the harness before any work here: `harness/RULES.md`, then `harness/agents/PROTOCOL.md`, then `harness/agents/LIFECYCLE.md`, then the role file you act as.
