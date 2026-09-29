from flask import Flask, request, render_template
import random
from flask import Blueprint
import sqlite3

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

for i in ber_sites:
    sName = i[0]
    sDesc = i[1]
    sTime = i[2]
    sCost = i[3]
    sAdd = i[4]
    sCat = i[5]
    newsite = site(sName, sDesc, sTime, sCost, sAdd, sCat)
    berlin_sites.append(newsite)

#function to make each site print into a checkbox item that the user can select from the HTML view. 

@bp.route('/BER_displaySites', methods=['GET', 'POST'])
def BER_displaySites():
    siteList = berlin_sites
    return render_template('survey.html', berlin_sites=siteList)