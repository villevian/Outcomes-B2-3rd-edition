import hashlib
from urllib.parse import quote
T='https://thumb.wikimedia.org/wikipedia/commons/thumb/'
RAW='''cork|Corkscrews_December_2014-1.jpg|Alvesgaspar|CC BY-SA 4.0|Two corkscrews|Corkscrews
torch|LED_Flashlights.jpg|Brownse10|CC BY-SA 4.0|Several torches|Torches
pegs|Clothes_pegs_2016-05-25_02.jpg|Santeri Viinamäki|CC BY-SA 4.0|Clothes pegs|Pegs
tap|Wasserhahn.jpg|Matthew Bowden, digitallyrefreshing.com|free with attribution|Water running from a tap|A tap
hoard|Compulsive_hoarding_Apartment.jpg|Grap|CC BY-SA 3.0|A flat full of boxes, bags and old things|A very full flat
shoes|Skor_från_1700-_till_1960-talet_-_Nordiska_Museet_-_NMA.0056302.jpg|Nordiska museet|CC BY 3.0|Old shoes in different styles|Shoes, Nordiska museet
shop|Stop&Shop.jpg|NYC Guru|CC BY-SA 4.0|Inside a supermarket|A supermarket
water|Clean_water_for_a_village_in_West_Lombok_(10686572086).jpg|Josh Estey, AusAID|CC BY 2.0|Clean water comes from a pipe in a village|Clean water, Indonesia
volun|Vilnius_Marathon_2015_volunteers_by_Augustas_Didzgalvis.jpg|Augustas Didžgalvis|CC BY-SA 4.0|A huge group of volunteers in green T-shirts|Volunteers, Vilnius
knit|Oma_strickt_Strümpfe.jpg|Sadarama|CC BY-SA 4.0|Hands knitting a sock|Knitting
climb|Crack_climbing_in_Indian_Creek,_Utah.jpg|Crystal|CC BY 2.0|A climber on a steep red rock|Climbing in Utah
run|London_Marathon_24.04.2016_-_DSC04997_(26015726153).jpg|Julian Mason|CC BY 2.0|Runners in a city marathon|London Marathon
para|Paragliding_1350361.jpg|Nevit Dilmen|CC BY-SA 3.0|A paraglider in the sky|Paragliding
hostel|Hostel_Dormitory.jpg|Let99|CC BY-SA 3.0|Bunk beds in a hostel room|A hostel
tents|Camping_Tents_in_the_Woods.jpg|Jess Mann|CC BY-SA 4.0|Tents among trees|Tents in the woods
hotel|Livorno_-_Hotel_Palazzo_-_2025-09-29_20-09-38_001.jpg|Terragio67|CC BY-SA 4.0|A grand yellow hotel by the water|Hotel Palazzo, Livorno
bag|20180520_Away_carryon_(1).jpg|TonyTheTiger|CC BY-SA 4.0|A small suitcase|A suitcase
light|Port_and_lighthouse_overnight_storm_with_lightning_in_Port-la-Nouvelle.jpg|Maxime Raynal|CC BY 2.0|Lightning over a port at night|A storm in France
fog|A_foggy_winter_morning.jpg|Abdul Momin|CC BY-SA 4.0|People walk through pink morning fog|Fog
hail|Granizo.jpg|NSSL|public domain|A very big hailstone|Hail
flood|Urban_flood_cropped.jpg|johndal|CC BY-SA 2.0|Shops on a street during a flood|A flood
hedge|Igel.JPG|Gibe|CC BY-SA 3.0|A hedgehog|A hedgehog
racc|Raccoon_in_Central_Park_(35264).jpg|Rhododendrites|CC BY-SA 4.0|A raccoon looks at the camera|A raccoon in New York
fox|Portrait_of_a_red_fox_in_Rautas_fjällurskog_(4×3).jpg|ClaudiaTen|CC BY-SA 4.0|A red fox|A fox in Sweden
bonsai|Bonsai,_Kenshin_Toge.jpg|Order of the Rose|CC BY 4.0|A very small tree in a pot|A bonsai
sunf|Sunflower_sky_backdrop.jpg|Fir0002|GFDL 1.2|A sunflower and blue sky|A sunflower
cams|Three_Surveillance_cameras.jpg|Hustvedt|CC BY-SA 3.0|Three security cameras on a wall|Cameras
graf|Former_roof_felt_factory_in_Tampere_Jun2012_003.jpg|Methem|CC0|A wall covered with graffiti|Graffiti, Tampere
riga|Riga_(33844464828).jpg|Jorge Franganillo|CC BY 2.0|The old town of Riga|Riga, Latvia
cells|Old_prison_cells_near_Mootwingee,_NSW._1976.jpg|John Hill|CC BY-SA 4.0|Two small old stone prison cells|Old prison cells, Australia
cowork|Coworking_space_S2M_Utrecht,_the_Netherlands.jpg|21st Innovator|CC0|People work at shared tables|A coworking space, Utrecht
bees|Beekeeper_2017_Honeybee_Conservancy,_College_of_DuPage.jpg|COD Newsroom|CC BY 2.0|A beekeeper at work|A beekeeper
mic|Shure_mikrofon_55S.jpg|Holger.Ellgaard|CC BY-SA 3.0|An old microphone|A microphone
cake|Delicious_Birthday_Cake_(14346969741).jpg|Jonathan Rolande|CC BY 2.0|A birthday cake|A birthday cake
ball|Congrats_bqt.jpg|Warren Denning|public domain|Bright balloons|Balloons
lift|Spalding_Building,_Portland,_Oregon_(2012)_-_15.JPG|Another Believer|CC BY-SA 3.0|Old lift doors|A lift, Portland
talk|Two_young_people_demonstrating_a_lively_conversation.jpg|Ananian|CC BY-SA 3.0|Two people talk and laugh|A lively conversation
van|White_Fiat_Ducato_Campervan_2006.jpg|User3204|CC BY 4.0|A white campervan|A campervan
back|Urban_backpacking.jpg|KF|public domain|Travellers with big backpacks|Backpackers
jam|World_Class_Traffic_Jam_2_(7454479488).jpg|joiseyshowaa|CC BY-SA 2.0|Hundreds of cars in a traffic jam|A traffic jam
bikel|050529_Barcelona_033b.jpg|Sergi Larripa|CC BY-SA 3.0|A bike lane in a city|A bike lane, Barcelona
tea|Longjing_tea_steeping_in_gaiwan.jpg|Difference engine|CC BY-SA 4.0|A cup of green tea|Tea
clown|Volontariclowndicorsia.JPG|Kurosawa|CC BY-SA 3.0|Hospital clowns in bright clothes|Clown volunteers, Italy
xray|Color_X-ray_photogram.jpg|NickSpiker|CC BY-SA 4.0|Glasses and a bottle, seen through with X-rays|An X-ray picture
wed|Hindu_wedding_rituals_b_(cropped).jpg|Will|CC BY-SA 2.0|A couple at their wedding|A wedding
hamm|Hammock11.jpg|Wikipediuh|CC BY-SA 4.0|A hammock|A hammock
hara|Young_ladies_at_Harajuku.jpg|moguphotos|CC BY-SA 2.0|Young women in bright kimonos|Coming of Age Day, Tokyo
atm|Früher_Bankautomat_von_Nixdorf.jpg|Stahlkocher|CC BY-SA 3.0|An old cash machine|An early cash machine
pig|Sparschwein_Haspa02.jpg|GeorgHH|public domain|A piggy bank|A piggy bank
lott|Texas_Lottery_drawing.jpg|Matt May|CC BY 2.0|A lottery machine with numbered balls|A lottery draw
bors|Borscht_served.jpg|liz west|CC BY 2.0|A bowl of red soup with sour cream|Borscht
varen|Varenyky_with_Potatoes_-_2026_-03.jpg|DemieK07|CC BY-SA 4.0|A plate of varenyky|Varenyky
wok|Wok_cooking.jpg|Wok to Walk|CC BY-SA 4.0|Food in a hot wok|Cooking in a wok
ramen|Shoyu_Ramen（Tokyo_Ramen）_-_01.jpg|Quercus acuta|CC BY-SA 4.0|A bowl of ramen|Ramen
street|StreetfoodNY.jpg|Totya|CC BY-SA 3.0|A street food stand|Street food, New York
waste|Food_Waste_Fiasco_(15819007150).jpg|Sean Aranda|CC BY-SA 2.0|People sit around a huge pile of good food|Food that was thrown away
phone|Telefon_BW_2012-02-18_13-44-32.JPG|Berthold Werner|CC BY-SA 3.0|An old telephone|An old phone
stall|Greek_sponges.JPG|KF|public domain|A stall that sells sea sponges|A sponge stall, Greece
bulb|Gluehlampe_01_KMJ.png|KMJ|CC BY-SA 3.0|A light bulb|A light bulb
proto|Prototype_circuit.jpg|Watty62|CC BY-SA 4.0|A home-made electronic circuit|A prototype
clock|2010-07-20_Black_windup_alarm_clock_face.jpg|Sun Ladder|CC BY-SA 3.0|An alarm clock|An alarm clock
veg|Marketvegetables.jpg|Jasper Greek Golangco|free use|Fresh vegetables at a market|Market vegetables'''
P={}
for l in RAW.splitlines():
    k,f,a,li,alt,n=l.split('|');m=hashlib.md5(f.encode()).hexdigest();q=quote(f,safe="()!*,'~")
    P[k]=dict(file=q,author=a,lic=li,alt=alt,name=n,base=f'{T}{m[0]}/{m[:2]}/{q}')
def url(k,w):
    p=P[k];e='.png' if p['file'].endswith('.png') else '';return f"{p['base']}/{w}px-{p['file']}"
