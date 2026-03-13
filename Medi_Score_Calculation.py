#Medi Score Calculation
#This program will calculate a patients medi score based on score tests used in health care
#The score is calculated using respiration rate, spo2, temperature & consciousness
#It also considers if the patient is on air or supplemental oxygen


#function which will calculate the respiration score, based on the respiration rate 
def respiration_score(rate):

    #returns the correct score for the given rate 
    if rate <= 8:
        return 3
    elif rate >= 9 and rate <= 11:
        return 1
    elif rate >= 12 and rate <= 20:
        return 0
    elif rate >= 21 and rate <= 24:
        return 2
    else:
        return 3


#function which will calculate the temperature score depending on the temperature 
def temperature_score(temp):

    #rounding the temperature to 1 decimal place is shown below 
    temp = round(temp, 1)

    if temp <= 35.0:
        return 3
    elif temp >= 35.1 and temp <= 36.0:
        return 1
    elif temp >= 36.1 and temp <= 38.0:
        return 0
    elif temp >= 38.1 and temp <= 39.0:
        return 1
    else:
        return 2


#funtion to calculate the oxygen saturation score
#this is dependant on the spo2 value and also if the patient is on air or supplemental oxygen 
def spo2_score(spo2, air_or_oxygen):

    if spo2 <= 83:
        return 3
    elif spo2 >= 84 and spo2 <= 85:
        return 2
    elif spo2 >= 86 and spo2 <= 87:
        return 1
    elif spo2 >= 88 and spo2 <= 92:
        return 0
    else:
        if air_or_oxygen == 0:
            return 0
        else: #else on oxygen 
            if spo2 >= 93 and spo2 <= 94:
                return 1
            elif spo2 >= 95 and spo2 <= 96:
                return 2
            else:
                return 3


#this is the main function that calculated the final medi score of the patient             
def medi_score_calculation(air_or_oxygen, consciousness, respiration_rate, spo2, temperature):

    score = 0 #score starts off at 0 

    #2 points will be added to the score if patient is on oxygen 
    if air_or_oxygen == 2:
        score += 2

    #3 points will be added if the patient isn't alert (CVPU)
    if consciousness != 0:
        score += 3

    #add the scores from all the other funtions 
    score += respiration_score(respiration_rate)
    score += temperature_score(temperature)
    score += spo2_score(spo2, air_or_oxygen)

    return score


# Example tests from mathcing the Github examples to show the results match 
print("patient 1 Medi Score: ", medi_score_calculation(0, 0, 15, 95, 37.1))
print("patient 2 Medi Score: ",medi_score_calculation(2, 0, 17, 95, 37.1))
print("patient 3 Medi Score: ",medi_score_calculation(2, 1, 23, 88, 38.5))

# Tests with temperatures that have 2 decimal places
print("patient 4 Medi Score: ",medi_score_calculation(0, 0, 15, 95, 37.16))
print("patient 5 Medi Score: ",medi_score_calculation(0, 0, 15, 95, 38.97))
