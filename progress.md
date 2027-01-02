Game plan for this project: This is going to be my second project after "Rebuilding MST".I mean second real project.

For the game plan :
                   I want to make something simple for seeing high impact news and over all market's health. (This tool will give me over view before i open charts)
                   
day1: i am trying to write logic to filter news for today and tommrow so that my tool won't get cluttered.

day2: trying to discover how to filter out date and time so that i can filter out high impact news and trying to redesign the thing to get it into a function

day 3 : still trying to figure out how to write the logic in function i am getting confued how to filter the events for today and tommrrow and also need a way to over come the problem of data as the forex factory only give data for this week and on weekends there will be a data miss match. 

day 4 : made new thing know as app.py to make ui with streamlit to diplay impact of news or news status

day 5 : i though main.py was not giving an optimal output so i chekced and found out that in my for loop on line 18 i did not include line  20 to 27 which were main line in filtering news . I fixed a lot of bugs in main.py and wrote logic for filtering through json and i can call it initial product soon gonna make ui  

day 6 : wrote the code for ui obviously with streamlit . we can call this initial product.

day 7 : here we go again we now have to find a way to get market data like candle and price data and make some thing that shows market is trending and volume is good to get some pree market info.
 i am thinking of pull data and performing operaion on market data with pandas 
 logic for market mood will be written in finace.py 

 day 8 : we did initiate finance.py we see wrote few lines in finance.py 