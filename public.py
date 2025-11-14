from flask import *
from database import *

public=Blueprint('public',__name__)


@public.route('/')
def home():
    return render_template("home.html")

@public.route('/register')
def register():
    return render_template("register.html")

@public.route('/admin_home')
def admin_home():
    return render_template("admin_home.html")


@public.route('/log',methods=['GET','POST'])
def login():

    if 'btn' in request.form:
        uname=request.form['un']
        passw=request.form['pw']

        qry="select * from login where username = '%s' and password = '%s'"%(uname,passw)
        res=select(qry)

        if res[0]['user_type']=='admin':
            return redirect(url_for('admin.admin_home'))
        elif res[0]['user_type']=='user':
            return redirect(url_for())
        
    return render_template('login.html')

@public.route('/register',methods=['post','get'])
def aregister():
    

    if 'log' in request.form:
        
        f_name=request.form['fname']
        last_name=request.form['lname']
        house_name=request.form['hname']
        state=request.form['state']
        place=request.form['place']
        gender=request.form['gender']
        phone=request.form['phone no']
        email=request.form['email']
        username=request.form['uname']
        password=request.form['password']
        
        

        log_qry="insert into login values(null,'%s','%s')"%(username,password)
        rs=insert(log_qry)

        qry="insert into users values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(rs,f_name,last_name,house_name,state, place,gender,phone,email)
        insert(qry)

        return '''<script>alert("Registered Successfully");window.location="register"</script>'''
    return render_template("register.html")