# Global Video Game Sales Analysis

Which games, consoles and markets sell the most? I used pandas to check and reshape 64,016 video game releases, then built an interactive dashboard with Plotly and Dash. Sales peaked with the games released in 2008, at 538 million copies, and Grand Theft Auto V outsold everything else by a wide margin.

[View the project page](https://gambal2.github.io/video-game-sales/)

![Global Video Game Sales Analysis](Video_Game_Sales_Thumbnail.png)

## The project

Mavendo Games is a fictional game company. Its leadership team wants a clearer view of the industry so they can work out which games and markets look promising, and they asked for a dashboard they could explore themselves.

I started by checking what the data could support. Every row has a title, console and genre, but only 29.6% have a sales figure. I left the gaps blank. Filling them with zeros would say those games sold nothing, and I don't know that.

The other catch was how the file is laid out. Each game gets a separate row for every console, so Grand Theft Auto V takes three of the top four rows on its own. I added its consoles together before ranking anything, which puts it at 64.3 million copies. Second place, Call of Duty: Black Ops, has 31.0 million. Seven of the top ten are Call of Duty games.

The dashboard has a dropdown for title, genre, publisher, developer or console, and radio buttons for total sales or a single region. Switching regions is where it gets interesting. North America accounts for 51% of all copies sold. Japan looks quite different from everywhere else: role-playing games are its biggest genre at 19% of sales, against 6.5% worldwide, while shooters make up only 5%, against 15% worldwide.

I built it twice, once in Python with Dash and once as an HTML file that opens in any browser. One warning for anyone reading the line chart: it drops off a cliff after 2018 because the sales data runs out. The market didn't collapse.

**Tools:** Python, pandas, Plotly, Dash, HTML, CSS, JavaScript

## Objectives, tasks and how I solved them

### Objective 1: Profile and QA the data

**Import the vgchartz-2024.csv file**<br>
I read the CSV with pandas and looked at its size and first few rows. It has 64,016 rows and 14 columns.

**Check that each column has an appropriate data type**<br>
Scores and sales were already numbers. The two date columns had loaded as text, so I converted them to dates. While I was there I looked for duplicates and found no fully repeated rows. I also checked that the four regions add up to total sales, and they do, within rounding.

**Rename "title", "genre", "publisher" and "developer" to start with capital letters**<br>
I renamed those four and left the other columns alone.

**Create a "release_year" column from "release_date"**<br>
I pulled the year out of the date and stored it as a nullable integer. About 11% of rows have no release date, and an ordinary integer column can't hold a blank. Counting releases by year then showed me that sales figures almost disappear after 2018 and stop completely after 2020.

![Share of rows filled in for each column](screenshots/04_objective_1_profile_qa.png)

**What I found:** Seven in ten releases have no sales figure.

### Objective 2: Prepare the data for visualization

**Create an "annual sales" table with total sales by year**<br>
I grouped by release year and summed total sales. Years with no sales figures at all stay out of the table, so they don't show up as zeros. Games without a release date had to be left out too, but they hold only 0.1% of sales.

**Create a "top 10 titles" table, ranked from highest to lowest**<br>
I summed each title across its consoles, then kept the ten largest. Grand Theft Auto V comes first with 64.29 million copies, and Call of Duty: Advanced Warfare is tenth with 21.78 million.

**What I found:** Ranking the raw rows would have counted the same game several times.

### Objective 3: Build an interactive dashboard

**Create a line chart of total sales by year**<br>
Plotly Express drew this straight from the annual sales table. Sales climb through the 1990s and early 2000s, peak in 2008, then fall.

**Create a bar chart of the top ten selling titles**<br>
I used horizontal bars because game names are long. I also flipped the axis so the best seller sits at the top.

**Add both charts to a dashboard with a dropdown and radio buttons**<br>
I laid it out in Dash. The dropdown holds the five categories, the radio buttons hold the five sales figures, and the two charts sit below them.

**Use the dropdown and radio buttons to control the charts**<br>
The radio buttons update both charts and the dropdown updates only the bar chart. Each change groups the data again and redraws. For the HTML version, I drew all 25 combinations ahead of time with the same functions, so both versions show the same numbers.

![Interactive dashboard](screenshots/05_objective_3_dashboard.png)

**What I found:** What sells depends a lot on the market, and Japan is the clearest example.

### Final question: In which year did total sales peak?

**2008.** Games released that year sold 538.11 million copies, ahead of 2009 (495.36 million) and 2010 (454.02 million). These are totals by release year, because the data doesn't say when each copy was sold.

## Files

- `video_game_sales.ipynb`: the full analysis
- `video_game_dashboard.py`: the Dash dashboard
- `video_game_dashboard.html`: the HTML dashboard, which needs no Python
- `index.html`: the project page
- `vgchartz-2024.csv` and `vg_data_dictionary.csv`: the data

## Run it yourself

```bash
pip install -r requirements.txt
python video_game_dashboard.py
```

Then open http://127.0.0.1:8050.
