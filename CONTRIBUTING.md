# Contributing

Everyone can add an open source project. You do not need to know Karthik, and your project does not need to be famous. It does need to work.

## Add your project in the browser

1. Star this repository.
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

## What gets accepted

- The repository is public and has an open source licence.
- The README explains what the project does and how to run it.
- The last change is less than two years old, and the repository is not archived.
- It is your original project. Please do not add forks.
- The description is true.
- One project per pull request. You can open more than one.

You may add a project that is not yours if it follows these rules.

## What does not get accepted

- Malware, or tools made to harm, spy on or deceive people.
- Repositories that are only an advert, or that do nothing without a paid account.
- Copies of courses, books or other people's work.

A star helps others find this list. It does not decide what gets accepted: every project is reviewed by the rules above.

## Change or remove a project

Edit or delete its file and open a pull request. If a project is broken, archived or not what it says, [open an issue](https://github.com/karthikrshet/awesome-open-source-projects/issues/new).

Do not edit the lists in README.md. They are written from the project files after every merge.
