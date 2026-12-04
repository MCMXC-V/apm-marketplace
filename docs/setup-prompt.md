# Let Claude Code set up the rest

Two steps you do yourself, then one prompt does the rest of the [pre-start checklist](curriculum.md#before-week-1-ready-to-start).

## Do these yourself first

1. **Make a GitHub account** at <https://github.com/signup>, if you don't have one. Your forks will be public, so never commit secrets or client code to them.
2. **Install Claude Code and sign in.** You need a Claude subscription, and **Pro** is plenty for the course: the free plan doesn't include Claude Code. Install the terminal version even if you'd rather work in the desktop app: the checklist checks `claude --version`, and the week 4 headless goal runs `claude -p` from a script.

   | OS | Install |
   | --- | --- |
   | Windows (PowerShell) | `irm https://claude.ai/install.ps1 \| iex` |
   | macOS, Linux, WSL | `curl -fsSL https://claude.ai/install.sh \| bash` |

   Open a new terminal, run `claude`, and follow the browser prompts to sign in. `claude --version` and `claude doctor` check the install.

   **Optional: the desktop app.** The [Claude desktop app](https://code.claude.com/docs/en/desktop) has Claude Code in its **Code** tab, with a diff view and a built-in terminal. It runs on Windows and macOS, and in beta on Ubuntu 22.04+ and Debian 12+. Sign in with the same account.

## Then paste this prompt

Make an empty folder for the course (for example `course`), then start Claude Code in it, either way:

- **In a terminal:** open a terminal in the folder and run `claude`.
- **In the desktop app:** open the **Code** tab, choose the folder as the project folder, and start a session. Leave **Worktree** off.

Paste the prompt below. Claude will check each tool, ask before it installs anything, and stop to let you sign in where only you can.

Read what it wants to run before you approve it. You can say no to any step and do it yourself.

````text
Help me get ready for the Agentic Software Delivery course. Work through the steps below in order, in this folder. Before you start, tell me which operating system and shell you've detected.

Rules:
- Check before you install: if a tool is already there at a suitable version, leave it alone.
- Ask me before every install, and say which command you'll run. Prefer my OS's usual package manager (winget on Windows, Homebrew on macOS, apt/dnf on Linux). Don't use sudo or an administrator shell unless there's no other way, and tell me first.
- After installing something, tell me if I need to open a new terminal (or, in the desktop app, start a new session) for it to be found, and wait for me.
- Never ask me to paste a password or token into this chat. Where I have to sign in, tell me the exact command and ask me to run it myself: in the terminal, by typing it after a "!" in this session (for example: ! gh auth login); in the Claude desktop app, in its Terminal pane (Ctrl+`). Wait for me to say it's done.
- If a step fails twice, stop, explain what went wrong, and move on to the next step. I'll ask the facilitator about it.

Steps:
1. Git. Check `git --version`. If git has no user.name or user.email set globally, ask me what to use and set them.
2. GitHub CLI. Check `gh --version`, install it if missing. Then check `gh auth status`; if I'm not signed in, ask me to run `gh auth login` myself, as above (GitHub.com, HTTPS, sign in with a web browser).
3. Python 3. Check `python3 --version` or `python --version` (on Windows, watch for the Microsoft Store alias that isn't a real Python). I want the latest Python, 3.15; if I have an older one, ask before installing 3.15 alongside it.
4. Node.js 26.13.1. Check `node --version`. If it's not exactly v26.13.1, suggest how to get it: a version manager I already have (fnm or nvm), or the installer for v26.13.1 from nodejs.org. Don't remove another Node version I might need without asking.
5. APM CLI 0.39.3. Check `apm --version`. If it's missing or a different version, install it with the APM installer pinned to v0.39.3:
   - Windows PowerShell: `$env:VERSION = "v0.39.3"; irm https://aka.ms/apm-windows | iex`
   - macOS/Linux: `curl -sSL https://aka.ms/apm-unix | sh -s -- @v0.39.3`
   If the installer is blocked, use `pipx install apm-cli==0.39.3` (or pip inside a virtual environment) instead.
6. Forks. Fork and clone both repositories into this folder, side by side:
   - calum-tomeny-epam/apm-marketplace
   - calum-tomeny-epam/island-hopper
   Use `gh repo fork <repo> --clone`. If I already have a fork, clone it instead of making a new one.
7. My starter issue, in my island-hopper fork:
   - turn on Issues in my fork (`gh repo edit <me>/island-hopper --enable-issues`)
   - read issue #1 in calum-tomeny-epam/island-hopper, and create an issue in my fork with the same title and the part of the body between the ✂️ lines
   - in the island-hopper folder, run `gh repo set-default <me>/island-hopper`, then `gh issue view 1` and confirm it shows my copy
8. The app. In the island-hopper folder run `npm ci`, then `npx playwright install chromium`, then `npm run verify`. Verify takes a few minutes; tell me if it fails and what the first error is.

Finish with a checklist table: each step, ✅ or ❌, the version or evidence you saw, and what I still need to do myself.
````

## If you'd rather do it by hand

Everything the prompt does is in the [curriculum's checklist](curriculum.md#before-week-1-ready-to-start) and the [island-hopper README](https://github.com/calum-tomeny-epam/island-hopper#readme).

## Do I need an MCP server to connect Claude to GitHub?

No. Claude Code runs the GitHub CLI (`gh`) in its shell, using the sign-in from `gh auth login`. That's how packs read issues (`gh issue view`) and open pull requests.
