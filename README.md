# Medi score calculation for the Aire Logic Tech Test 
This repository contains my solution for the Medi Score calculation task 

## How I approached the task 
I broke down the problem into smaller functions so that each observation (respiration_rate, temperature and Spo2) has its own scoring system. This made the code a little easier to read.

The main function 'medi_score_calculation' adds on points for the patients that are on oxygen and those who are not alert. Then it calls the other functions and adds the results together.

## Testing 
I used the patients from the Github description for the first 3 tests to show that my results match the ones that were in the examples. I also did 2 extra tests that include the temperature containing two decimal places to make sure that the temperature rounding works properly. 
