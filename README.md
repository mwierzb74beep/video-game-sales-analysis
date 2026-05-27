# Video Game Sales Analysis
An analysis of a video game sales dataset using python.

## Main Files
1. vgchartz-2024.csv - CSV file containing the original dataset, taken from here: https://www.kaggle.com/datasets/asaniczka/video-game-sales-2024
2. vg_sales.py - Python script used to answer questions about the dataset from a business point of view
3. vg_sales_clean.csv - Cleaned CSV file created by vg_sales.py, used to create Tableau dashboard found here: 
    https://public.tableau.com/app/profile/michael.wierzbicki1551/viz/VideoGameSalesThroughtheDecades/Dashboard1

## Questions Investigated
1. How do critic scores relate to sales performance, and has that changed over time?
2. Which regions contribute most to global game sales?
3. How has sales volume shifted across genres over time? *(i.e. which markets are worth getting into?)*
4. Which developers consistently produce highly rated games?

## Key Findings
1. There definitely appears to be a correlation between a game's critic score and numbers of sales, although a very weak one. 
2. North America overwhelmingly contributes to sales numbers, with every region peaking around 2008 and significantly decreasing down by 2020.
    Not an unexpected finding with such a large population compared to other regions such as Japan.
3. Action games have stayed a consistently popular option, with sports and shooter games having their time in the spotlight as well.
    Likely caused by the popularity of game franchisess such as FIFA and Call of Duty.
4. About half of the recorded game scores fell between a critic score of 7 and 8, highlighting a bit of a skewed rating system similar to the normal academic grading scale. 

## Future Questions to Answer
1. With few entries after 2020, how have these trends changed since the pandemic?
2. While North America is a main factor in game sales, does that change by developer or genre? 
3. Is NA still a major factor when population is accounted for?
