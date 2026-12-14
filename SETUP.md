# Java 2050 Master Profile — Setup & Customization Guide

Welcome, **Vaibhav Shinde (`@vaibhavshinde8265`)**!  
This repository (`vaibhavshinde8265/vaibhavshinde8265`) is your special **GitHub Profile Repository** — anything in `README.md` appears directly at the top of `https://github.com/vaibhavshinde8265`.

---

## 1. Publish to GitHub (If Not Yet Created)
1. Sign in to GitHub as **`vaibhavshinde8265`**.
2. Create a **new public repository** named **`vaibhavshinde8265`** (must match your exact username).
3. Push this folder to the `main` branch:
   ```bash
   git init -b main
   git add .
   git commit -m "feat: launch 2050 Java master profile"
   git remote add origin https://github.com/vaibhavshinde8265/vaibhavshinde8265.git
   git push -u origin main
   ```
4. Open the **Actions** tab on GitHub and run **Update 2050 Java Profile SVGs** (`Run workflow`) once so GitHub immediately syncs your live contribution calendar and repository stats.

---

## 2. Make Your GitHub Profile Look Legendary (Profile Settings)
Go to **GitHub -> Edit profile** (`https://github.com/settings/profile`) and fill in:
- **Name:** `Vaibhav Shinde`
- **Bio:** `Java & Backend Developer | Core Java • Hibernate ORM • Spring Boot • Building Scalable CRUD & Enterprise Systems`
- **Location:** `Pune, India` (or your city)
- **Website / LinkedIn:** Add your portfolio or LinkedIn URL

### Pin Your Best Java Repositories
On `https://github.com/vaibhavshinde8265`, click **Customize your pins** and pin:
1. `Product-Management-System`
2. `Hibernate`
3. `core_java`
4. `vaibhavshinde8265` (this master profile repo)

Also add clean 1-line descriptions to `core_java` and `Hibernate` in each repo's **About** settings so visitors immediately see what each project does!

---

## 3. Customize Your Details
Edit `data/profile.json` to update:
- `name`, `location`, `roles`, `subtitle`
- `neofetch` rows (Core Java, Persistence, Spring Boot, Flagship project)
- `tech_stack` items on the 3D sphere
- `featured_repos` shown in `featured-projects.svg`

Then regenerate SVGs locally (zero extra packages needed, Python 3.10+ stdlib only):
```bash
python scripts/render_profile.py
```

---

## 4. Automatic Daily Updates
The workflow in `.github/workflows/update-profile.yml` runs automatically every day at `00:00 UTC` (and whenever you push changes to `data/profile.json` or `scripts/`). It fetches your latest GitHub repositories, stars, followers, streaks, and 365-day contribution heatmap and updates the SVGs automatically.
