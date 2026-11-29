from app import app
from models import db,Cafes

cafes=[
    {
    "c_name":"Haldiram's",
    "address":"6A, 7A, 7B And 8, Ground Floor, Electronic Metro Station, Sector 63, Noida",
    "city":"Noida",
    "latitude":28.628015,
    "longitude":77.375167,
    "vibe":"restaurant,pure-veg,family",
    "opening_hours":"8:30 AM–11 PM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None
    },
    {
    "c_name":"Xero Degrees",
    "address":"Metro Station, Shop No. 5B-1, Noida Electronic City, Sector 63, Noida, Uttar Pradesh 201309",
    "city":"Noida",
    "latitude":28.627782,
    "longitude":77.374933 ,
    "vibe":"music,date-spot",
    "opening_hours":"11 AM–11 PM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None
    },
    {
    "c_name":"Cafe Delhi Heights",
    "address":"Shop No. 05, Ground Floor, D Square - Mall and Food Court, H Block, Sector 63, Noida, Uttar Pradesh 201309",
    "city":"Noida",
    "latitude":28.625981,
    "longitude":77.375523 ,
    "vibe":"cozy,date-spot",
    "opening_hours":"11 AM–12 AM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    },
    {
    "c_name":"Mc Donald''s",
    "address":"No. H-224-I, Ground & First Floor, Near Volkswagen Showroom / Indian Oil Petrol Pump, Rasoolpur, Sector 63, Noida, Uttar Pradesh 201309",
    "city":"Noida",
    "latitude":28.6247552,
    "longitude":77.3753081 ,
    "vibe":"kids-friendly,party",
    "opening_hours":"10:00 AM to 11:00 PM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    },
    {
    "c_name":"Dasaprakash",
    "address":"H 36, Block H, Connaught Place, New Delhi, Delhi 110001",
    "city":"Delhi",
    "latitude":28.6346754,
    "longitude":77.2177385 ,
    "vibe":"kids-friendly,family,restaurant,pure-veg",
    "opening_hours":"8:00 AM to 11:59 PM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    },
    {
    "c_name":"Tan Coffee",
    "address":"35/8, H-Block, Connaught Place H-35/5, 35/6 35/7, New Delhi, Delhi 110001",
    "city":"Delhi",
    "latitude":28.634637,
    "longitude":77.218215 ,
    "vibe":"cozy,quiet,wifi,date-spot,breakfast,work-friendly",
    "opening_hours":"8 AM–1 AM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    },
    {
    "c_name":"Hashery",
    "address":" B-12/1, Middle Cir, Block B, Connaught Place, New Delhi, Delhi 110001",
    "city":"Delhi",
    "latitude":28.6342664,
    "longitude":77.2180918 ,
    "vibe":"cozy,quiet,wifi,date-spot,bakery,work-friendly,study-friendly",
    "opening_hours":"11:30 AM–11:30 PM",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    },
    {
    "c_name":"OTB Cafe",
    "address":" B-14/1-6, Middle Circle, Connaught Place (near H&M), New Delhi – 110001",
    "city":"Delhi",
    "latitude":28.6343601,
    "longitude":77.2182711 ,
    "vibe":"music,outdoor",
    "opening_hours":"12:00 PM – 11:00 PM ",
    "total_rating":0,
    "rating_count":0,
    "added_by":"test",
    "osm_id":None    
    }
        ]

with app.app_context():
    for cafe in cafes:
        existing_cafe=Cafes.query.filter_by(
            c_name=cafe["c_name"]
        ).first()

        if not existing_cafe:
            new_cafe=Cafes(**cafe)
            db.session.add(new_cafe)
    db.session.commit()
print("sample cafes added successfully")