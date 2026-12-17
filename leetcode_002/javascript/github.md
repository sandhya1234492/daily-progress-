# GitHub Push – Short Notes

## 1. What is GitHub Push?
`git push` is a command used to upload our local Git commits to a remote GitHub repository.

**In simple words:** Push means sending our code from our computer to GitHub.

## 2. Why Do We Use GitHub Push?
- To upload our code to GitHub.
- To save project changes online.
- To share code with others.
- To maintain project history.
- To collaborate with team members.

## 3. GitHub Push Workflow

**Working Directory → Staging Area → Local Repository → GitHub Repository**

1. Modify your code.
2. Add changes using `git add`.
3. Save changes using `git commit`.
4. Upload changes using `git push`.

## 4. Important Commands

| Command | Meaning |
|---|---|
| `git status` | Check file changes |
| `git add .` | Stage all changes |
| `git add filename` | Stage a specific file |
| `git commit -m "message"` | Save changes locally |
| `git push` | Upload commits to GitHub |
| `git push origin main` | Push the main branch to GitHub |
| `git log` | View commit history |
| `git remote -v` | Check remote repository URL |

## 5. How to Push a Project to GitHub

**Step 1: Initialize Git**
```bash
git init
```

**Step 2: Add Files**
```bash
git add .
```

**Step 3: Commit Changes**
```bash
git commit -m "Initial commit"
```

**Step 4: Connect GitHub Repository**
```bash
git remote add origin <repository-url>
```

**Step 5: Push Code**
```bash
git push -u origin main
```

## 6. What is Origin?
`origin` is the default name given to a remote repository.

## 7. What is Main?
`main` is the default branch name commonly used for the primary project branch.

## 8. What Does -u Mean?
`-u` sets the upstream branch.

It connects your local branch with the remote branch, making future pushes easier.

After the first push, you can usually use:
```bash
git push
```

## 9. Git Push vs Git Commit

| Git Commit | Git Push |
|---|---|
| Saves changes locally | Uploads commits to GitHub |
| Works on your computer | Sends changes to remote repository |
| Creates a commit | Transfers commits |

## 10. Common Git Push Errors

- **Rejected push:** Remote repository has changes you don't have.
- **Authentication failed:** Login or authentication issue.
- **Remote not found:** Incorrect remote URL.
- **No upstream branch:** Local branch is not connected to a remote branch.

## 11. Best Practices

- Write meaningful commit messages.
- Push code regularly.
- Never push passwords or API keys.
- Check changes before pushing.
- Use `.gitignore` for unnecessary files.
- Pull remote changes before pushing when needed.

## 12. Interview Questions

1. What is Git push?
2. Why do we use Git push?
3. What is a remote repository?
4. What is origin?
5. What is the difference between commit and push?
6. What is the use of `git push -u origin main`?
7. Can we push code without committing?
8. What happens when a push is rejected?

### Remember This Workflow

```bash
git add .
git commit -m "Your message"
git push
```

**Easy way to remember:**
- `git add` → Select changes.
- `git commit` → Save changes locally.
- `git push` → Upload changes to GitHub.