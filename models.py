from flask_sqlalchemy import SQLAlchemy
from datetime import datetime,timezone 


ALLOWED_VIBES=["cozy","pet-friendly","outdoor","study-friendly","vegan","wifi","rooftop","music","dance-floor","family","kids-friendly","work-friendly","breakfast",
"quiet","vintage","date-spot","late-night","bookish","board-games","pure-veg","restaurant","fine-dining","party","buffet","bar","thai","chinese","italian","bakery","korean"]

DEFAULT_FOODITEMS=["Cold Coffee","Brownie","Tiramisu","Sandwich","Garlic Bread","Hot Chocolate","Latte",
                   "Mocha","Matcha","Chai","Mojito","Peri-Peri Fries","Pizza","Cheesecake","Waffles","Noodles",
                   "Paneer","Momos","Biryani","Fried Rice"]
db = SQLAlchemy()

class User(db.Model):

    id = db.Column("id",db.Integer,primary_key=True)
    name=db.Column("name",db.String(80),unique=True,nullable=False)
    email=db.Column("email",db.String(120),unique=True,nullable=False)
    password=db.Column(db.String(256),nullable=False)
    avatar=db.Column(db.String(150),nullable=False) #stores the selected avatar's filename.

class Pending(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda:datetime.now(timezone.utc))

class Cafes(db.Model):
    c_id=db.Column(db.Integer,primary_key=True)
    c_name=db.Column(db.String(80),nullable=False)
    address=db.Column(db.String(150),nullable=False)
    city=db.Column(db.String(80),nullable=False)
    latitude=db.Column(db.Float,nullable=False)
    longitude=db.Column(db.Float,nullable=False)
    vibe= db.Column(db.String(120), nullable=True)
    opening_hours=db.Column(db.String(80),nullable=False)
    total_rating=db.Column(db.Float,nullable=False,default=0)
    rating_count=db.Column(db.Integer,nullable=False,default=0)
    created_at =db.Column(db.DateTime,nullable=True,default=lambda:datetime.now(timezone.utc))
    img_url=db.Column(db.String(300),nullable=False,default="none")
    added_by=db.Column(db.String(80),nullable=False,default="none")
    osm_id=db.Column(db.String(50),unique=True,nullable=True)
    reviews=db.relationship("Reviews",backref="cafe",order_by="desc(Reviews.created_at)",cascade="all, delete-orphan")
    food_items=db.relationship("Food",backref="cafe",order_by="desc(Food.counter)",cascade="all,delete-orphan")


    @property
    def average_rating(self):
        if self.rating_count==0:
            return 0
        return self.total_rating / self.rating_count

class Reviews(db.Model):
    r_id=db.Column(db.Integer,primary_key=True)
    c_id=db.Column(db.Integer,db.ForeignKey("cafes.c_id"),nullable=False)
    userid=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    name=db.Column(db.String(80),nullable=False)
    rating=db.Column(db.Integer,nullable=False)
    remark=db.Column(db.Text,nullable=False)
    created_at=db.Column(db.DateTime,nullable=True,default=lambda:datetime.now(timezone.utc))
    user=db.relationship("User",backref="reviews")
    

class Food(db.Model):
    f_id=db.Column(db.Integer,primary_key=True)
    c_id=db.Column(db.Integer,db.ForeignKey("cafes.c_id"),nullable=False)
    item=db.Column(db.String(80),nullable=False)
    counter=db.Column(db.Integer,default=0)

class FoodLikes(db.Model): #for unique likes from users
    l_id=db.Column(db.Integer,primary_key=True)
    f_id=db.Column(db.Integer,db.ForeignKey("food.f_id"),nullable=False)
    userid=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    __table_args__=(db.UniqueConstraint("f_id","userid"),)