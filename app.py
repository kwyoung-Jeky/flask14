#app.py
from flask import Flask, request, render_template, jsonify, session, redirect, Response

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import User

import requests


engine = create_engine("mysql+pymysql://ktech:ktech!%40#$@127.0.0.1/iot14")

app = Flask(__name__)
app.secret_key = "ktech-secret-key"

@app.route("/test")
def test() :
    return render_template("test.html")

@app.before_request
def login_required() : 
    # 로그인 없이 접근 가능한 페이지 목록
    public_endpoints = ["login", "static"]
    
    if request.endpoint in public_endpoints : return
    
    if session.get("user_id") is None :
        return render_template("login.html") 

@app.route("/user")
def user():
    
    with Session(engine) as db_session :
        rows = db_session.scalars(select(User)).all()
        result = []
        
        for row in rows:
            user = row
            result.append({
                "user_id" : user.user_id,
                "login_id" : user.login_id,
                "password" : user.password,
                "user_name": user.user_name,
                "email" : user.email,
                "create_at" : user.create_at,
                "updated_at" :user.updated_at
            })
            
        return jsonify(result)

@app.route("/home")
@app.route("/")
def index() :
    return "Hello Flask"

@app.route("/welcome")
def welcome() :
    return render_template("welcome.html")

@app.route("/login", methods=["GET", "POST"])
def login() :
    if request.method == "POST" :
        user_id = request.form.get("user_id")
        password = request.form.get("password")
        
        with Session(engine) as db_session :
            
            stmt = select(User).where(User.login_id == user_id)
            user = db_session.scalar(stmt)

            if user is not None and user.password == password :
                session["user_id"] = user.user_id
                session["user_name"] = user.user_name
                
                return redirect("/welcome")
                #return render_template("welcome.html", user = user)
            else :
                print("id 혹은 pw 잘못 입력했음.")    
                
    return render_template("login.html")

@app.route("/logout")
def logout() :
    session.clear()
    return redirect("/login")
    
@app.route("/predict", methods=["GET", "POST"]) 
def predict() :
   
    if request.method == "POST" :
        father = request.form.get("father")
        mother = request.form.get("mother")
        gender = request.form.get("gender")        
        response = requests.post("http://127.0.0.1:5001/predict", json = {"father" : father, "mother": mother, "gender":gender})
        return jsonify({"predicted_height": response.json()["predicted_height"]})
    
    
    return render_template("predict_height.html")


#print("실제 요청 url :",response.url)
#print("상태 코드 : ", response.status_code)
#print("응답 길이 : ", len(response.text))
#print("HTML 본문 : ", response.text[:])

'''  
@app.route("/users")
def users() :
    users = []
    users.append(User("kwon young", "1234"))
    users.append(User("Cho seung kyu", "4567"))
    users.append(User("gorani", "0000"))
    
    return render_template("users.html", users = users)
'''

if __name__ == "__main__" :
    # 회훈씨 질문 : debug True 모드와 False모드의 차이
    app.run(debug = True, use_reloader=False)
    
 
