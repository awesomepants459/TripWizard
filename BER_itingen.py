from flask import Flask, request, render_template
import random
from flask import Blueprint
import sqlite3

'''For the Google Maps Directions'''
import googlemaps
from datetime import datetime
import re

API_KEY = "AIzaSyDBAZFLnr8Bw4bwCWpERJS4eIVzyXZdXQk"
gmaps = googlemaps.Client(key=API_KEY)

bp = Blueprint("berlin", __name__)

class site():
  def __init__(self, siteName, siteDesc, siteTime, siteCost, siteAddress, siteCategory):
      self.__name = siteName
      self.__desc = siteDesc
      self.__time = siteTime
      self.__cost = siteCost
      self.__address = siteAddress
      self.__category = siteCategory

  def get_name(self):
      stri = str(self.__name)
      return stri

  def get_desc(self):
      stri = str(self.__desc)
      return stri

  def get_time(self):
      ti = int(self.__time)
      return ti

  def get_cost(self):
      stri = "Cost: $"
      stri += self.__cost
      return stri

  def get_address(self):
      return self.__address

  def get_category(self):
      return self.__category

class day():
    def __init__(self, site1, site2, site3, site4, site5, site6):
        self.__s1 = site1
        self.__s2 = site2
        self.__s3 = site3
        self.__s4 = site4
        self.__s5 = site5
        self.__s6 = site6

    def get_s1(self):
        return self.__s1

    def get_s2(self):
        return self.__s2

    def get_s3(self):
        return self.__s3

    def get_s4(self):
        return self.__s4

    def get_s5(self):
        return self.__s5

    def get_s6(self):
        return self.__s6

    '''This method deals with the way that we chose to handle time. It takes the time input and converts it into regular time.'''
    def time_converter(self, timeNum):
        time = timeNum
        toMinutes = (3/5)
        timeString = str(time)
        length = len(timeString)
        
        if length == 4:
            hour = int(timeString[0])
            hour *= 10
            hour2 = int(timeString[1])
            hour += hour2
            minute = timeString[2]
            if minute !="0":
                numMinute = int(minute)
                numMinute *= 10
                numMinute2 = int(timeString[3])
                numMinute += numMinute2
                minute = numMinute
                minute *= toMinutes
                minute = round(minute)
            else:
                numMinute2 = int(timeString[3])
                if numMinute2 == 0:
                    minute = "00"
                elif numMinute2 == 1:
                    minute = "01"
                elif numMinute2 == 2:
                    minute = "02"
                elif numMinute2 == 3:
                    minute = "03"
                elif numMinute2 == 4:
                    minute = "04"
                elif numMinute2 == 5:
                    minute = "05"
                elif numMinute2 == 6:
                    minute = "06"
                elif numMinute2 == 7:
                    minute = "07"
                elif numMinute2 == 8:
                    minute = "08"
                elif numMinute2 == 9:
                    minute = "09"
            print(str(hour) + ":" + str(minute))
        else:
            hour = int(timeString[0])
            minute = timeString[1]
            if minute !="0":
                numMinute = int(minute)
                numMinute *= 10
                numMinute2 = int(timeString[2])
                numMinute += numMinute2
                minute = numMinute
                minute *= toMinutes
                minute = round(minute)
            else:
                numMinute2 = int(timeString[2])
                if numMinute2 == 0:
                    minute = "00"
                elif numMinute2 == 1:
                    minute = "01"
                elif numMinute2 == 2:
                    minute = "02"
                elif numMinute2 == 3:
                    minute = "03"
                elif numMinute2 == 4:
                    minute = "04"
                elif numMinute2 == 5:
                    minute = "05"
                elif numMinute2 == 6:
                    minute = "06"
                elif numMinute2 == 7:
                    minute = "07"
                elif numMinute2 == 8:
                    minute = "08"
                elif numMinute2 == 9:
                    minute = "09"
        time = str(hour) + ":" + str(minute) + ":"
        return time
            
    def fullDayInformation(self):
        '''This method prints out all the information of the itinerary. It puts it all together. '''
        '''Leave hotel: Start of Day'''
        time = 850
        happening = str(self.time_converter(time))
        happening += "\t"
        happening += "Leave Hotel and go to " + self.__s1.get_name() + ". \n\n"
        time += 50

        '''Arrive at Site 1'''
        happening += str(self.time_converter(time))
        happening += "\tArrive at " + self.__s1.get_name() + ". \n\t\t"
        s1desc = self.__s1.get_desc()
        happening += s1desc + "\n\t\t"

        '''Display Address so user can get the route'''
        happening += "Address: "
        s1address = self.__s1.get_address()
        happening += s1address
        happening += "\n\n"

        '''Account for time spent at the site'''
        time += self.__s1.get_time()

        if self.__s2 != 0:
            '''Leave Site 1, go to Site 2'''
            happening += str(self.time_converter(time))
            happening += "\tLeave " + self.__s1.get_name() + " and go to " + self.__s2.get_name() + ". \n\n"
            time += 50

            happening += str(get_route_info(s1address, self.__s2.get_address()))
            
            '''Arrive at Site 2'''
            happening += str(self.time_converter(time))
            happening += "\tArrive at " + self.__s2.get_name() + ". \n\t\t"
            s2desc = self.__s2.get_desc()
            happening += s2desc + "\n\t\t"
            happening += "Address: "
            s2address = self.__s2.get_address()
            happening += s2address
            happening += "\n\n"
            '''Account for time spent at the site'''
            time += self.__s2.get_time()

            if self.__s3 != 0:
                '''Leave Site 2, go to Site 3'''
                happening += str(self.time_converter(time))
                happening += "\tLeave " + self.__s2.get_name() + " and go to " + self.__s3.get_name() + ". \n\n"
                time += 50
            
                '''Arrive at Site 3'''
                happening += str(self.time_converter(time))
                happening += "\tArrive at " + self.__s3.get_name() + ". \n\t\t"
                s3desc = self.__s3.get_desc()
                happening += s3desc + "\n\t\t"
                happening += "Address: "
                s3address = self.__s3.get_address()
                happening += s3address
                happening += "\n\n"
                '''Account for time spent at the site'''
                time += self.__s3.get_time()
            
                if self.__s4 != 0:
                    '''Leave Site 3, go to Site 4'''
                    happening += str(self.time_converter(time))
                    happening += "\tLeave " + self.__s3.get_name() + " and go to " + self.__s4.get_name() + ". \n\n"
                    time += 50
            
                    '''Arrive at Site 4'''
                    happening += str(self.time_converter(time))
                    happening += "\tArrive at " + self.__s4.get_name() + ". \n\t\t"
                    s4desc = self.__s4.get_desc()
                    happening += s4desc + "\n\t\t"
                    happening += "Address: "
                    s4address = self.__s4.get_address()
                    happening += s4address
                    happening += "\n\n"
                    '''Account for time spent at the site'''
                    time += self.__s4.get_time()
            
                    if self.__s5 != 0:
                        '''Leave Site 4, go to Site 5'''
                        happening += str(self.time_converter(time))
                        happening += "\tLeave " + self.__s4.get_name() + " and go to " + self.__s5.get_name() + ". \n\n"
                        time += 50
            
                        '''Arrive at Site 5'''
                        happening += str(self.time_converter(time))
                        happening += "\tArrive at " + self.__s5.get_name() + ". \n\t\t"
                        s5desc = self.__s5.get_desc()
                        happening += s5desc + "\n\t\t"
                        happening += "Address: "
                        s5address = self.__s5.get_address()
                        happening += s5address
                        happening += "\n\n"
                        '''Account for time spent at the site'''
                        time += self.__s5.get_time()
            
                        if self.__s6 != 0:
                            '''Leave Site 5, go to Site 6'''
                            happening += str(self.time_converter(time))
                            happening += "\tLeave " + self.__s6.get_name() + " and go to " + self.__s6.get_name() + ". \n\n"
                            time += 50
            
                            '''Arrive at Site 6'''
                            happening += str(self.time_converter(time))
                            happening += "\tArrive at " + self.__s6.get_name() + ". \n\t\t"
                            s6desc = self.__s6.get_desc()
                            happening += s6desc + "\n\t\t"
                            happening += "Address: "
                            s6address = self.__s6.get_address()
                            happening += s6address
                            happening += "\n\n"
                            '''Account for time spent at the site'''
                            time += self.__s6.get_time()
                        else:
                            '''no site 6, no more time adjustments'''
                    else:
                        '''no site 5, no more time adjustments'''
                else:
                    '''no site 4, no more time adjustments'''
            else:
                '''no site 3, no more time adjustments'''
        else:
            '''no site 2, no more adjustments.'''
            
        return happening

class itinerary():
    def __init__(self, day1, day2, day3, day4):
        self.__d1 = day1
        self.__d2 = day2
        self.__d3 = day3
        self.__d4 = day4

    def printFullItinerary(self):
        str = "Day 1: \n\n"
        d1full = self.__d1.fullDayInformation()
        str += d1full
        if self.__d2 != 0:
            str += "\n\nDay 2: \n\n"
            d2full = self.__d2.fullDayInformation()
            str += d2full
            if self.__d3 != 0:
                str += "\n\nDay 3: \n\n"
                d3full = self.__d3.fullDayInformation()
                str += d3full
                if self.__d4 != 0:
                    str += "\n\nDay 4: \n\n"
                    d4full = self.__d4.fullDayInformation()
                    str += d4full
        else:
            '''Dont do anything, there's only one day'''
        return str

def get_route_info(start, finish):

    mode = "transit"
    directions = gmaps.directions(start, finish, mode, departure_time=datetime.now())

    if not directions:
        return None

    leg = directions[0]["legs"][0]

    # For driving, use live traffic duration if available; otherwise use standard duration
    duration_data = leg.get("duration_in_traffic", leg["duration"])

    # 'value' returns duration in seconds -> divide by 60 for minutes
    duration_seconds = duration_data["value"]
    duration_minutes = round(duration_seconds / 60)

    return duration_minutes






'''Berlin Sites Database'''
conn = sqlite3.connect('berlin.db')
cursor = conn.cursor()

# Create a table
cursor.execute('''
CREATE TABLE IF NOT EXISTS berlin (
    name,
    desc,
    time,
    cost,
    address,
    category
)
''')
conn.commit()

#insert name, desc, time, ccost, address, category
cursor.execute("INSERT INTO berlin VALUES ('Brandenburg Gate', 'A historic landmark symbolizing peace and unity', '25', '0', 'Pariser Platz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('East Side Gallery', 'The longest remaining section of the Berlin Wall, adorned with colorful murals.', '75', '0', 'Mühlenstraße 79-81', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Reichstag Building', 'The seat of the German Parliament, offering panoramic views of Berlin.', '200', '0', 'Platz der Republik 1', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Wall Memorial', 'A poignant reminder of the Cold War division of Berlin.', '150', 'o', 'Bernauer Straße 111', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Museum Island', 'A UNESCO World Heritage Site housing five world-class museums.', '400', '5', 'Museum Island', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Cathedral', 'A magnificent Baroque cathedral with stunning interior and exterior.', '100', '5', 'Am Lustgarten 4', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Checkpoint Charlie', 'A former border crossing point between East and West Berlin.', '25', '0', 'Friedrichstraße 43-45', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Tiergarten Park', 'A vast urban park with diverse flora, fauna, and historical monuments.', '100', '0', 'Tiergarten', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin TV Tower', 'A striking television tower offering panoramic views of the city.', '200', '15', 'Potsdamer Platz 1', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Charlottenburg Palace', 'A magnificent Baroque palace and gardens, once the residence of Prussian royalty.', '300', '10', 'Spandauer Damm 10-22', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Pergamon Museum', 'A world-renowned museum housing ancient artifacts from Greece, Rome, and the Middle East.', '200', '15', 'Bodestraße 1-2', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Humboldt Forum', 'A cultural complex dedicated to world cultures, history, and art.', '250', '10', 'Unter den Linden 2', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Berlin Zoo', 'One of the oldest zoos in the world, home to a diverse range of animals.', '250', '15', 'Hahnstraße 13', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Viktoriapark', 'A picturesque hilltop park offering stunning views of the city.', '200', '0', 'Kreuzbergstraße 70', 'nature')")
cursor.execute("INSERT INTO berlin VALUES ('Hackescher Markt', 'A vibrant district with historic courtyards, shops, and restaurants.', '200', '10', 'Rosenthaler Straße 40-41', 'family')")
cursor.execute("INSERT INTO berlin VALUES ('Bebelplatz', 'A historic square associated with the Nazi book burning of 1933.', '25', '0', 'Bebelplatz', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Gedenkstätte Berliner Mauer', 'A memorial site commemorating the victims of the Berlin Wall.', '100', '0', 'Bernauer Straße 111', 'historical')")
cursor.execute("INSERT INTO berlin VALUES ('Topographie des Terrors', 'A historical museum dedicated to the history of Nazi terror.', '150', '0', 'Niederkirchnerstraße 8', 'historical')")

cursor.execute("SELECT * FROM berlin")
ber_sites = cursor.fetchall()
berlin_sites = []
conn.close()

BER_siteNames = []

for i in ber_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    berlin_sites.append(newsite)
    BER_siteNames.append(sName)

#function to make each site print into a checkbox item that the user can select from the HTML view. 

def gen_BERitin(siteList, daynum):
    random.shuffle(siteList)

    newSiteList = []

    for item in siteList:
        if item in BER_siteNames:
            '''Find the placement of the site in the site names list, which has the same placement as the list with site classes.'''
            locator = BER_siteNames.index(item)
            newSiteList.append(berlin_sites[locator])

    '''Day Sort - sort the sites into days'''
    day1List = []
    day2List = []
    day3List = []
    day4List = []
    messed_up = False

    if daynum == 1 and len(siteList) >= 1:
        for item in newSiteList:
            day1List.append(item)     

    elif daynum == 2 and len(siteList) >= 2:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)

    elif daynum == 3 and len(siteList) >= 3:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)
                if newSiteList:
                    item = newSiteList.pop(0)
                    day3List.append(item)

    elif daynum == 4 and len(siteList) >= 4:
        while newSiteList:
            item = newSiteList.pop(0)
            day1List.append(item)
            if newSiteList:
                item = newSiteList.pop(0)
                day2List.append(item)
                if newSiteList:
                    item = newSiteList.pop(0)
                    day3List.append(item)
                    if newSiteList:
                        item = newSiteList.pop(0)
                        day4List.append(item)
    else:
        errorMsg = "Too few days for the sites selected!"
        messed_up = True

    '''First Day Block - there has to be sites in the first day, make the class.'''
    site1 = day1List.pop(0)
    if day1List:
        site2 = day1List.pop(0)
        if day1List:
            site3 = day1List.pop(0)
            if day1List:
                site4 = day1List.pop(0)
                if day1List:
                    site5 = day1List.pop(0)
                    if day1List:
                        site6 = day1List.pop(0)
                    else: 
                        site6 = 0
                else:
                    site5 = 0
                    site6 = 0
            else:
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0

    firstDay = day(site1, site2, site3, site4, site5, site6)

    '''Second Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day2List:
        site1 = day2List.pop(0)
        if day2List:
            site2 = day2List.pop(0)
            if day2List:
                site3 = day2List.pop(0)
                if day2List:
                    site4 = day2List.pop(0)
                    if day2List:
                        site5 = day2List.pop(0)
                        if day2List:
                            site6 = day2List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0

    if site1 != 0:
        secondDay = day(site1, site2, site3, site4, site5, site6)
    else:
        secondDay = 0

    '''Third Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day3List:
        site1 = day3List.pop(0)
        if day3List:
            site2 = day3List.pop(0)
            if day3List:
                site3 = day3List.pop(0)
                if day3List:
                    site4 = day3List.pop(0)
                    if day3List:
                        site5 = day3List.pop(0)
                        if day3List:
                            site6 = day3List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0
    
    if site1 != 0:
        thirdDay = day(site1, site2, site3, site4, site5, site6)
    else:
        thirdDay = 0

    '''Fourth Day Block - if there's sites, we make the class, if not it's a zero.'''
    if day4List:
        site1 = day4List.pop(0)
        if day4List:
            site2 = day4List.pop(0)
            if day4List:
                site3 = day4List.pop(0)
                if day4List:
                    site4 = day4List.pop(0)
                    if day4List:
                        site5 = day4List.pop(0)
                        if day4List:
                            site6 = day4List.pop(0)
                        else:
                            site6 = 0
                    else:
                        site5 = 0
                        site6 = 0
                else:
                    site4 = 0
                    site5 = 0
                    site6 = 0
            else:
                site3 = 0
                site4 = 0
                site5 = 0
                site6 = 0
        else:
            site2 = 0
            site3 = 0
            site4 = 0
            site5 = 0
            site6 = 0
    else:
        site1 = 0
        site2 = 0
        site3 = 0
        site4 = 0
        site5 = 0
        site6 = 0
    
    if site1 != 0:
        fourthDay = day(site1, site2, site3, site4, site5, site6)
    else:
        fourthDay = 0    

    if messed_up:
        myItinerary = errorMsg
    else:
        myItinerary = itinerary(firstDay, secondDay, thirdDay, fourthDay)

    return myItinerary



@bp.route('/BER_itingen', methods=['POST'])
def BER_itingen():
    if request.method == 'POST':
        '''Grab the selected sites and days from the manual survey'''
        siteList = request.form.getlist('sites')
        days = int(request.form['days'])

        createdItinerary = gen_BERitin(siteList, days)
        itin = createdItinerary.printFullItinerary()

        return render_template('itinerary.html', itin=itin)
    else:
        return render_template('berlin.html')