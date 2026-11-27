from flask_sqlalchemy import SQLAlchemy
from datetime import datetime,timezone 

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

class Reviews(db.Model):
    r_id=db.Column(db.Integer,primary_key=True)
    c_id=db.Column(db.Integer,db.ForeignKey("Cafes.c_id"))
    userid=db.Column(db.Integer,db.ForeignKey("User.id"),nullable=False)
    name=db.Column(db.String(80),db.ForeignKey("User.name"))
    rating=db.Column(db.Integer)
    remark=db.Column(db.String(300))
    created_at=db.Column(db.DateTime,nullable=True)

class Food(db.Model):
    f_id=db.Column(db.Integer,primary_key=True)
    c_id=db.Column(db.Integer,db.ForeignKey("Cafes.c_id"))
    item=db.Column(db.String(80),nullable=False)
    counter=db.Column(db.Integer,default=0)