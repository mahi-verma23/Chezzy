from flask import Flask,render_template,session,flash,url_for,request,redirect,jsonify
from models import db,User,Pending,Cafes,Reviews,Food,ALLOWED_VIBES,DEFAULT_FOODITEMS
from werkzeug.security import generate_password_hash,check_password_hash
from datetime import timedelta,datetime,timezone
from functools import wraps
from flask_login import current_user
import math
import requests

app = Flask(__name__)
app.secret_key="1234"

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///chezzy.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]= False

app.config["PERMANENT_LIFETIME_SESSION"]= timedelta(hours=24)
app.config["SESSION_REFRESH_EACH_REQUEST"]=True

db.init_app(app)

@app.before_request
def delete_pending():
    cutoff=datetime.now(timezone.utc).replace(tzinfo=None)-timedelta(hours=24)

    expired=Pending.query.filter(
        Pending.created_at<cutoff
    ).delete()

    if expired:
        db.session.commit()

    #check unauth api requests
    if request.path.startswith("/api/") and "user_id" not in session:
        return jsonify({"error":"login required"}),401
    
    #checks whether loggedin users still exist
    if "user_id" in session:
        user=db.session.get(User,session["user_id"])
        if not user:
            session.clear()
            if request.path.startswith("/api/"):
                return jsonify({"error":"login required"}),401
            
            flash("Your session has expired.Please login again","error")
            return redirect(url_for("login"))

        if request.endpoint in("login","register"):
            return redirect(url_for('home'))

def login_required(f):
    @wraps(f)
    def decorated_function(*args,**kwargs):
        if "user_id" not in session:
            flash("Login to continue","error")
            return redirect(url_for("login"))
        return f(*args,**kwargs)
    return decorated_function

@app.route("/")
@app.route("/home")
@login_required
def home():
    user = db.session.get(User, session["user_id"])

    avatar_map={
    "character_1m_full_body.png": "character_1m_circle.png",
    "character_2m_full_body.png": "character_2m_circle.png",
    "character_3m_full_body.png": "character_3m_circle.png",

    "character_1-bf.png": "character_1fc.png",
    "character_2bf.png": "character_2fc.png",
    "character_3-bf.png": "character_3fc.png",
    "character_4-bf.png": "character_4fc.png"
    }
    avatar_fn=user.avatar.split("/")[-1]
    circle_avatar=avatar_map.get(avatar_fn)
    return render_template("home.html",user=current_user,circle_avatar=circle_avatar)


@app.route("/register",methods=["POST","GET"])
def register():
    if request.method=="POST":
        name=request.form.get("username","").strip()
        email=request.form.get("email","").strip().lower()
        password=request.form.get("password","")

        if not name or not email or not password:
            flash("All fields are required","error")
            return render_template("register.html")
        
        if len(name)<3 or len(name)>15:
            flash("Username must be 3-15 characters long","error")
            return render_template("register.html",username=name)
        
        if len(password)<6:
            flash("Password must be 8 characters!","error")
            return render_template("register.html")

        existing_user = User.query.filter_by(name=name).first()
        if existing_user:
            flash("Username already exists!","error")
            return render_template("register.html",username=name)

        existing_email=User.query.filter_by(email=email).first()
        if existing_email:
            flash("Email already registered","error")
            return render_template("register.html",username=name)


        password_hash=generate_password_hash(password)

        pending=Pending(name=name,email=email,password=password_hash)

        db.session.add(pending)
        db.session.commit()

        session["pending_registration_id"]=pending.id
        flash("Details registered successfully!","success")

        return redirect(url_for("avatar"))

    
    return render_template("register.html")

@app.route("/login",methods=["POST","GET"])
def login():
    if request.method=="POST":
        email=request.form.get("email","").strip()
        password=request.form.get("password","").strip()

        user=User.query.filter_by(email=email).first()

        if not user or not check_password_hash(user.password,password):
            flash("Invalid email or password","error")
            return render_template("login.html")

        session.permanent = True

        session["user_id"]=user.id
        session["username"]=user.name
        flash("Login successful🥰!!","success")
        return redirect(url_for("home"))
        

    return render_template("login.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/avatar", methods=["GET","POST"])
def avatar():
    if request.method=="POST":
        pending_id=session.get("pending_registration_id")
        if not pending_id:
            ("Registration session expired,register again","error")
            return redirect(url_for("register"))
        pending=db.session.get(Pending,pending_id)

        if not pending:
            session.pop("pending_registration_id",None)
            flash("Registration not found,Please register again.", "error")
            return redirect(url_for("register"))

        selectedav=request.form.get("avatar","")

        allowed_avatars = [
            "assets/avatars/nine_separate_avatar_images/character_1m_full_body.png",
            "assets/avatars/nine_separate_avatar_images/character_2m_full_body.png",
            "assets/avatars/nine_separate_avatar_images/character_3m_full_body.png",
            "assets/avatars/nine_separate_avatar_images/character_1-bf.png",
            "assets/avatars/nine_separate_avatar_images/character_2bf.png",
            "assets/avatars/nine_separate_avatar_images/character_3-bf.png",
            "assets/avatars/nine_separate_avatar_images/character_4-bf.png"
        ]

        if selectedav not in allowed_avatars:
            flash("Please select valid avatar","error")
            return render_template("avatar.html")

        new_user=User(
            name=pending.name,
            email=pending.email,
            password=pending.password,
            avatar=selectedav

        )

        db.session.add(new_user)
        db.session.delete(pending)

        db.session.commit()

        session.pop("pending_registration_id",None)
        flash("Account created successfully!","success")
        return redirect(url_for('login'))

    return render_template("avatar.html")

@app.route("/add")
@login_required
def add():
    flash("Cafe added successfully!", "success")
    return render_template("add.html")

@app.route("/profile")
@app.route("/account")
@login_required
def profile():
    user=db.session.get(User,session["user_id"])
    return render_template("profile.html",user=user)

@app.route("/cafes")
def cafes():
    all_cafes=Cafes.query.order_by(Cafes.created_at.desc()).all()
    return render_template("list.html",cafes=all_cafes,cafe_count=len(all_cafes))
    # all_cafes=[]
    # return render_template("list.html",cafes=all_cafes,cafe_count=0)

@app.route("/cafe_detail/<int:c_id>")
@login_required
def cafe_detail(c_id):
    cafe=Cafes.query.get_or_404(c_id)
    return render_template("cafe.html",cafe=cafe)

@app.route("/review/<int:c_id>",methods=["POST"])
@login_required
def add_review(c_id):
    cafe=db.session.get(Cafes,c_id)
    if not cafe:
        flash("Cafe not found","error")
        return redirect(url_for("home"))
    user= db.session.get(User,session["user_id"])

    rating=request.form.get("rating",type=int)
    remark=request.form.get("remark","").strip()

    if not rating or rating<1 or rating>5:
        flash("Please give a rating between 1 and 5","error")
        return redirect(url_for("home"))

    new_rev=Reviews(
        c_id=c_id,
        userid=user.id,
        name=user.name,
        rating=rating,
        remark=remark
    )

    db.session.add(new_rev)
    db.session.commit()

    cafe.total_rating+=rating;
    cafe.rating_count+=1;
    average=cafe.total_rating/cafe.rating_count;


    flash("Review submitted.Thank you!","success")
    return redirect(url_for("home"))

@app.route('/test-rating')
def test_rating():
    return render_template('test_rating.html')

@app.route("/api/nearby",methods=["POST"])
def nearby_cafes():
    data = request.get_json(silent=True)
    if not isinstance(data,dict):
        return jsonify({"error":"invalid or missing JSON body"}),400

    latitude=data.get("latitude")
    longitude=data.get("longitude")

    if (isinstance(latitude,bool)or
        not isinstance(latitude,(int,float))or
        not math.isfinite(latitude)or
        not -90 <= latitude <=90):
        return jsonify({"error":"Invalid latitude"}),400

    if (isinstance(longitude,bool) or
        not isinstance(longitude,(int,float))or
        not math.isfinite(longitude) or
        not -180<=longitude<=180):

        return jsonify({"error":"Invalid longitude"}),400

    radius = data.get("radius",1500)

    if (isinstance(radius,bool) or
        not isinstance(radius,(int,float))or
        not math.isfinite(radius)
        or not 200<=radius<=3000):
        return jsonify({"error":"Invalid radius must be between 200 and 3000m "}),400

    return jsonify({"message":"Coordinates valid",
                    "latitude":latitude,
                    "longitude":longitude,
                    "radius":radius}),200
    overpass_url = "https://overpass-api.de/api/interpreter"



@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out!","success")
    return redirect(url_for('login'))

if __name__== "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

