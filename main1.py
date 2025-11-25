def hotelcost(nights):
    return 208 * nights

def planeridecost(city):
    if 'Paris' == city:
        return 1029
    elif 'Napoli' == city:
        return 1147
    elif 'Athens' == city:
        return 1273
    elif 'Dubai' == city:
        return  763      
    
def rentalcarcost(days):
    if days >= 10:
        return 45 * days - 60
    elif days >= 7:
        return 45 * days - 40
    else:
        return 50 * days
    
def tripcost(city,days,spendingmoney):
    return rentalcarcost(days) + hotelcost(days) + planeridecost(city) + spendingmoney

print('cost of car rental: ',rentalcarcost(5))
print('cost of plane ride:  ',planeridecost('Dubai'))
print('cost of hotel room: ',planeridecost('Dubai'))
print('total cost of trip: ' ,tripcost('Dubai',7,50))
print(tripcost('Napoli',6,500))
        
    