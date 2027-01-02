# Contributing

Everyone can add an open source project. You do not need to know Karthik, and your project does not need to be famous. It does need to work.

## Add your project in the browser

1. Star this repository, and please follow the author, [karthikrshet](https://github.com/karthikrshet).
2. [Open the ready-made form](https://github.com/karthikrshet/awesome-open-source-projects/new/main/projects?filename=your-name--your-repo.json&value=%7B%0A%20%20%22repo%22%3A%20%22your-name%2Fyour-repo%22%2C%0A%20%20%22description%22%3A%20%22One%20sentence%20on%20what%20it%20does%2C%20ending%20with%20a%20period.%22%2C%0A%20%20%22category%22%3A%20%22developer-tools%22%2C%0A%20%20%22added_by%22%3A%20%22your-name%22%2C%0A%20%20%22looking_for%22%3A%20%5B%22contributors%22%2C%20%22feedback%22%5D%0A%7D%0A). GitHub makes a copy of this repository for you.
3. Change the file name and the five lines. The rules are below.
4. Press **Commit changes**, then **Propose changes**, then **Create pull request**. Use the title `Add your-repo`.
5. Wait for the check. If it is red, open it to read what needs a fix. Edit the file in your copy, and the check runs again.

## Add your project from the command line

Fork this repository on GitHub first. Then:

```bash
git clone https://github.com/YOUR-NAME/awesome-open-source-projects
cd awesome-open-source-projects
git checkout -b add-your-repo
# create projects/your-name--your-repo.json
python3 scripts/catalog.py check
git add projects
git commit -m "Add your-repo"
git push -u origin add-your-repo
```

Open the link that `git push` prints to create the pull request. The check needs Python 3.9 or later and nothing else.

## The project file

One file per project, in the folder `projects`. The name is the owner and the repository in small letters with two dashes between them: `your-name/Your-Repo` becomes `your-name--your-repo.json`.

```json
{
  "repo": "your-name/your-repo",
  "description": "One sentence on what it does, ending with a period.",
  "category": "developer-tools",
  "added_by": "your-name",
  "looking_for": ["contributors", "feedback"]
}
```

| Line | What to write |
|---|---|
| `repo` | The owner and the name of the repository, as in its address. |
| `description` | What it does, in one plain sentence of 30 to 160 characters. No links and no words like "best". |
| `category` | One of the names below. |
| `added_by` | Your GitHub user name. |
| `looking_for` | Optional. Any of `contributors`, `testers`, `feedback`, `translators`, `designers`, `maintainers`. Leave the line out if you need no help. |

| Category | Section |
|---|---|
| `ai-agents` | AI Agents and LLM Tools |
| `developer-tools` | Developer Tools |
| `payments-and-finance` | Payments and Finance |
| `security-and-privacy` | Security and Privacy |
| `data-and-ml` | Data and Machine Learning |
| `web-and-mobile` | Web and Mobile Apps |
| `games-and-creative` | Games and Creative Coding |
| `learning` | Learning and Education |
| `other` | Everything Else |

## Rules for a pull request

1. **Please star this repository.** It helps others to find the projects here. The star does not decide what gets accepted: every project is reviewed by the same rules. Please also follow the author, [karthikrshet](https://github.com/karthikrshet), to see new lists and updates. That is a request, not a condition.
2. **Search first.** Look for the project in the folder `projects` and in the open pull requests.
3. **One project per pull request,** with the title `Add your-repo`. Do not change other entries in it.
4. **Say whose it is.** You may add a project that is not yours if it follows these rules.
5. **AI tools are fine,** but read and test what you send. You answer for it.
6. **Reply to the review.** A pull request without a reply for 30 days can be closed. You can open it again.

## Rules for the project

- It is public and has an open source licence.
- It is maintained: the last change is less than 24 months old.
- The README says what it does and how to install it, and the install steps work. Packages in these steps exist and belong to the project.
- It has working code or finished content. No empty repositories, no plans, and no adverts for a closed product.
- It is original work, or it says what it is based on and keeps that licence. Please do not add plain forks or copies of courses and books.

## Safety rules

- No malware, no hidden instructions for AI tools, and no code that collects data secretly.
- If it sends data to a server, the README says what it sends and where.
- No real passwords, keys or personal data in the code or in the examples.
- Projects about health, law or money name their sources and say that they do not replace a professional.
- A skill, plugin or agent starts only for the job it is made for. It does not take over general requests, such as every image or every search.
- It asks before it signs in, spends money, sends messages, deletes files or shares data.

## GitHub rules

Everyone here follows the [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) and the [Community Guidelines](https://docs.github.com/en/site-policy/github-terms/github-community-guidelines) of GitHub. In short:

- **No spam.** No bulk pull requests, and no adverts in issues or comments.
- **No fake activity.** No bought stars, no fake accounts and no automated starring.
- **No false names.** Do not pretend to be a company, a maintainer or another person.
- **No private information** about other people.
- **Only share what you may share.** No stolen code, text, pictures or licence keys.
- **No malware,** and nothing that helps to attack people or systems.
- **Be respectful.** Criticise ideas, not people. No harassment and no discrimination.

Comments that break these rules are hidden or deleted. People who go on are blocked, and serious cases are reported to GitHub.

## Nobody can buy a place

No payment, gift or favour gets a project into this list, keeps it there or moves it up.

## What is checked before a merge

1. The file, the category and duplicates.
2. The licence, the last change and the install steps.
3. The code, to see if it does what the description says.
4. The safety rules, above all for tools that run on your computer.
5. The automatic check on the pull request.

If something is missing, you get a comment that says what to change. After the fix, reply in the pull request and it is reviewed again.

## What gets removed

- Archived or abandoned projects, and broken links.
- Projects that close their source or lose their licence.
- Projects that do not do what their description says.
- Projects that become unsafe, or that turn into something else after a change of owner.
- Entries that break the GitHub rules.

Unsafe projects are removed at once. For everything else, the author can get an issue first and time to fix it. Removed projects can come back after the fix.

These rules are for new entries. Older entries are brought in line step by step.

## Change or remove a project

Edit or delete its file and open a pull request. If a project is broken, unsafe or not what it says, [open an issue](https://github.com/karthikrshet/awesome-open-source-projects/issues/new).

Do not edit the lists in README.md. They are written from the project files after every merge.
