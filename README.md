# My Makeup Log

## Questions

1. Which makeup style takes me the longest to complete?
2. Do I spend more time doing my makeup for certain occasions?
3. Which makeup style gives me the highest satisfaction rating?

## Data Dictionary

| Column | Type | Units | How I Record It |
|---|---|---|---|
| Date | Date | YYYY-MM-DD | Date of the makeup session |
| MakeupType | Text | Category | Natural Glam or Full Glam |
| TimeSpentMinutes | Integer | Minutes | Time taken to complete my makeup |
| ProductsUsed | Integer | Number of products | Count the products used |
| Occasion | Text | Category | College, Work or Going Out |
| SatisfactionRating | Integer | Scale of 1–5 | Rate how satisfied I am with my makeup |

## Description of the Project

For this assignment, I chose to track my personal makeup habits. I wanted to find out how much time I spend doing different makeup looks, whether the occasion makes a difference, and which style I prefer.

I collected my own data and stored it in a CSV file. I used Python and SQLite to store the records in a database, pandas to analyse the information, and matplotlib to create graphs.

I also created an interactive menu so users can view the records, see averages, display graphs and add new makeup sessions.

## Data Collection

I recorded my makeup information manually in a CSV file using Visual Studio Code. For each session, I recorded the date, makeup type, time spent, products used, occasion and satisfaction rating.

I regularly uploaded my changes to GitHub so there is a record of how my dataset developed.

### Evidence of Data Collection

**CSV records entered in VS Code**

![Data Collection](data/images/data_collection.png)

**GitHub commit history**

![GitHub Commits](data/images/data_commits.png)

## Instructions for Use

1. Download or clone the GitHub repository.
2. Open the MyMakeupLog folder in VS Code.
3. Make sure Python is installed.
4. Install pandas and matplotlib using `python -m pip install pandas matplotlib`.
5. Run `python database.py` to load the CSV records into SQLite.
6. Run `python main.py` to open the interactive menu.
7. Enter a menu option to view the makeup records, calculate averages, display graphs or add a new record.
8. Select option 8 to exit.

To run the analysis separately, use `python analysis.py`.

## How It Works

The project uses three Python files.

**database.py:** Creates the SQLite table, reads the CSV file, checks for invalid data and loads the valid records into the database. It also runs SQL queries to calculate averages and display information.

**analysis.py:** Uses pandas to analyse the makeup data and matplotlib to create graphs.

**main.py:** Provides an interactive menu where users can view records, compare makeup styles, check satisfaction ratings, display graphs and enter new makeup sessions.

### Interactive Menu

![Interactive Menu](data/images/menu.png)

### Makeup Analysis Graph

![Makeup Graph](data/images/makeup_graph.png)

## Findings

These findings are based on the 22 makeup sessions recorded between 3 November and 1 December 2026.

### 1. Which makeup style takes the longest?

Full Glam took an average of **27.94 minutes**, compared with **7 minutes** for Natural Glam.

This shows that Full Glam takes considerably longer to complete.

### 2. Does the occasion affect makeup time?

The average makeup times were:

- College: 26.88 minutes
- Going Out: 21.43 minutes
- Work: 20.71 minutes

In my recorded sessions, I spent the most time doing my makeup for college.

### 3. Which makeup style has the highest satisfaction rating?

Full Glam had an average satisfaction rating of **4.47 out of 5**, while Natural Glam had an average of **2.4 out of 5**.

Based on my ratings, I was generally more satisfied with Full Glam.

### Limitations

My dataset contains more Full Glam sessions than Natural Glam sessions, which makes the comparison less balanced.

The results also describe my personal makeup habits and may not apply to other people.

## List of Files in the Project

| File | Purpose |
|---|---|
| README.md | Project documentation |
| data/makeup_log.csv | Manually recorded makeup data |
| database.py | SQLite database creation and SQL queries |
| analysis.py | pandas analysis and matplotlib graphs |
| main.py | Interactive Python application |
| makeup.db | SQLite database |
| images/ | Screenshots and evidence |

## References

- [Data Centric Programming Assignment 2026](https://github.com/skooter500/dcp26-assignment)
- [Python Documentation](https://docs.python.org/3/)
- [pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)

## What I Am Most Proud Of

I am most proud of creating my own Python application using data that I collected myself. At first, I was only recording my makeup information in a CSV file, but I managed to turn it into a working program using SQLite, pandas and matplotlib. I am especially proud of the interactive menu because it allows users to view records, compare makeup styles, see graphs and add new makeup sessions. It was also interesting to see how my own data could be used to find patterns in my makeup routine.

## What I Learned

During this assignment, I learned how to collect and organise data in a CSV file and use Python to store it in an SQLite database. I also learned how to write SQL queries to calculate averages and group information. Using pandas and matplotlib helped me understand how to analyse data and present the results in graphs. I improved my understanding of GitHub by regularly committing and uploading my work. One challenge was getting different parts of the program to work together, but testing the code step by step helped me understand how everything works.
