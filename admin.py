from flask import *
from database import *


admin=Blueprint('admin',__name__)

@admin.route('/admin_home')
def admin_home():
    return render_template("admin_home.html")





@admin.route('/register',methods=['post','get'])
def admnregister():
    

    if 'log' in request.form:
        
        f_name=request.form['fname']
        last_name=request.form['lname']
        house_name=request.form['hname']
        state=request.form['state']
        place=request.form['place']
        print(place)
        Gend=request.form['gen']
        phone=request.form['phone no']
        email=request.form['email']
        username=request.form['uname']
        password=request.form['password']
        
        

        log_qry="insert into login values(null,'%s','%s','user')"%(username,password)
        rs=insert(log_qry)

        qry="insert into users values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(rs,f_name,last_name,house_name,state,place,Gend,phone,email)
        insert(qry)

        return '''<script>alert("Registered Successfully");window.location="/register"</script>'''
    return render_template("register.html")

@admin.route('/manage_noti',methods=['post','get'])
def manage_noti():
    data={}
    yep="select * from notifications"
    data['view']=select(yep)
    if 'submit' in request.form:
        title=request.form['title']
        desc=request.form['description']
        qry="insert into notifications values(null,'%s','%s',curdate())"%(title,desc)
        insert(qry)
        return '''<script>alert("addded");window.location="manage_noti"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from notifications where notification_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

        if 'update' in request.form:
            title=request.form['title']
            desc=request.form['description']
            
           

            uu="update notifications set title='%s',description='%s' where notification_id='%s' "%(title,desc,n_id)
            update(uu)

            return '''<script>alert("updated");window.location="manage_noti"</script>'''
        
    

    if act=="delete":
        dele="delete from notifications where notification_id='%s' "%(n_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage_noti"</script>'''
       
    
    

    return render_template("manage_noti.html",data=data)


    
    


@admin.route('/view_registered')
def view_registered():
    data={}
    qry1="select * from users"
    res=select(qry1)
    data['user']=res

    return render_template("view_registered.html",data=data)



@admin.route('/manage_places',methods=['post','get'])
def manage_places():
    data={}
    yep="SELECT * FROM places INNER JOIN place_type ON places.type_id=place_type.place_type_id"
    data['view']=select(yep)
    type="select  * from place_type"
    data['type']=select(type)
    if 'submit' in request.form:
        place_name=request.form['place_name']
        latitude=request.form['latitude']
        longitude=request.form['longitude']
        type=request.form['type']
        title=request.form['title']
        desc=request.form['desc']
        
        pl="insert into places values(null,'%s','%s','%s','%s','%s','%s')"%(place_name,latitude,longitude,type,title,desc)
        insert(pl)
        

        return '''<script>alert("Addded :)");window.location="manage_places"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from notifications where place_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

        if 'update' in request.form:
            title=request.form['title']
            desc=request.form['description']
            
           

            uu="update notifications set title='%s',description='%s' where notification_id='%s' "%(title,desc,n_id)
            update(uu)

        return '''<script>alert("updated");window.location="manage_places.html"</script>'''
        
    

    if act=="delete":
        dele="delete from notifications where notification_id='%s' "%(n_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage_places.html"</script>'''
       
    
    

    return render_template("manage_places.html",data=data)










# @admin.route('/manage transportation_type',methods=['post','get'])
# def manage transportation_type():
#     data={}
#     yep="select * from details"
#     data['view']=select(yep)
#     if 'submit' in request.form:
#         type_name=request.form['type_name']
#         qry="insert into  values(null,'%s')"%(type_name)
#         insert(qry)
#         return '''<script>alert("addded");window.location="manage transportation_type"</script>'''
    
    
    
#     if 'action' in request.args:
#         act=request.args['action']
#         n_id=request.args['id']

#     else:
#         act=None

#     if act=="update":
#         pop="select * from details where transportation_type_id='%s'"%(n_id)
#         data['up']=select(pop)
#         print(data['up'])

#         if 'update' in request.form:
#             type_name=request.form['type_name']
            
#             uu="update transportation type set type_name='%s' where transportation_id='%s' "%(type_name,n_id)
#             update(uu)

#             return '''<script>alert("updated");window.location="manage transportation_type"</script>'''
        
    

#     if act=="delete":
#         dele="delete from type_name where transportation_id='%s' "%(n_id)
#         delete(dele)

#         return '''<script>alert("deleted");window.location="/manage transportation_type"</script>'''
       
    
    

#     return render_template("manage transportation_type.html",data=data)










@admin.route('/view_feedback',methods=['post','get'])
def view_feedback():
    data={}
    yep="select * from feedback inner join users using(login_id)"
    data['view']=select(yep)

    return render_template("view_feedback.html",data=data)



admin.route('/manage_noti',methods=['post','get'])
def manage_noti():
    data={}
    yep="select * from notifications"
    data['view']=select(yep)
    if 'submit' in request.form:
        title=request.form['title']
        desc=request.form['description']
        qry="insert into notifications values(null,'%s','%s',curdate())"%(title,desc)
        insert(qry)
        return '''<script>alert("addded");window.location="manage_noti"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from notifications where notification_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

        if 'update' in request.form:
            title=request.form['title']
            desc=request.form['description']
            
           

            uu="update notifications set title='%s',description='%s' where notification_id='%s' "%(title,desc,n_id)
            update(uu)

            return '''<script>alert("updated");window.location="manage_noti"</script>'''
        
    

    if act=="delete":
        dele="delete from notifications where notification_id='%s' "%(n_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage_noti"</script>'''
       
    
    

    return render_template("manage_noti.html",data=data)


    
    


@admin.route('/view_registered_users')
def view_registeredusers():
    data={}
    qry1="select * from users"
    res=select(qry1)
    data['user']=res

    return render_template("view_registered.html",data=data)



@admin.route('/manage_packages',methods=['post','get'])
def manage_packages():
    data={}
    plc="select * from packages"
    data['plc']=select(plc)
    yep="select * from packages"
    data['view']=select(yep)
    if 'submit' in request.form:
        Hotel_id=request.form['hotel_id']
        Title=request.form['Title']
        Description=request.form['Description']
        Amount=request.form['Amount']
        
        
        qry="insert into packages values(null,'%s','%s','%s','%s')"%(Hotel_id,Title,Description,Amount)
        insert(qry)
        return '''<script>alert("addded");window.location="manage_packages"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        p_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from package where package_name='%s'"%(p_id)
        data['up']=select(pop)
        print(data['up'])

        if 'update' in request.form:
            hotel_id=request.form['hotel_id']
            title=request.form['title']
            description=request.form['description']
            amount=request.form['amount']
            
            
            return '''<script>alert("updated");window.location="manage_package"</script>'''
        
    if act=="delete":
        dele="delete from hotels where hotel_id='%s' "%(p_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage_package"</script>'''
       
    
    return render_template("manage_packages.html",data=data)






@admin.route('/view_registered',methods=['post','get'])
def view_registeredS():
    data={}
    yep="select * from view_registered"
    data['view']=select(yep)

    return render_template("view_registered.html",data=data)



# @admin.route('/manage_hotels',methods=['post','get'])
# def manage_hotels():
#     data={}
#     yep="select * from hotels"
#     data['view']=select(yep)
#     if 'submit' in request.form:
#         hotel_name=request.form['hotel_name']
#         about=request.form['about']
#         latitude=request.form['latitude']
#         longitude=request.form['longitude']
#         phone=request.form['phone']
#         email=request.form['email']
#         photo=request.form['photo']
#         place_id=request.form['place_id']
      
#         qry="insert into packages values(null,'%s','%s','%s','%s','%s','%s','%s','%s')"%(hotel_name,about,latitude,longitude,phone,email,photo,place_id)
#         insert(qry)
#         return '''<script>alert("Addded :)");window.location="manage_hotels"</script>'''
    
    
    
#     if 'action' in request.args:
#         act=request.args['action']
#         n_id=request.args['id']

#     else:
#         act=None

#     if act=="update":
#         pop="select * from hotels where hotel_id='%s'"%(n_id)
#         data['up']=select(pop)
#         print(data['up'])

#         # if 'update' in request.form:
#         #     title=request.form['title']
#         #     desc=request.form['description']
            
           

#         #     uu="update notifications set title='%s',description='%s' where hotel_id='%s' "%(title,desc,n_id)
#         #     update(uu)

#         return '''<script>alert("updated");window.location="manage_hotels"</script>'''
        
    

#     if act=="delete":
#         dele="delete from hotels where hotel_id='%s' "%(n_id)
#         delete(dele)

#         return '''<script>alert("deleted");window.location="/manage_hotels"</script>'''
       
    
    

#     return render_template("manage_hotels.html",data=data)




@admin.route('/manage_hotels',methods=['post','get'])
def manage_hotels():
    data={}
    pp="select * from hotels"
    data['plc']=select(pp)
    yep="select * from hotels"
    data['view']=select(yep)
    if 'submit' in request.form:
        hotel_name=request.form['hotel_name']
      
        qry="insert into `hotels` values(null,'%s')"%(hotel_name)
        insert(qry)
        return '''<script>alert("Addded :)");window.location="manage_hotels"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from hotels where hotel_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

        if 'update' in request.form:
            title=request.form['title']
            desc=request.form['description']
            
           

            uu="update  set title='%s',description='%s' where hotel_id='%s' "%(title,desc,n_id)
            update(uu)

            return '''<script>alert("updated");window.location="manage_hotels"</script>'''
      

    if act=="delete":
        dele="delete from hotel where hotel_id='%s' "%(n_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage_hotels"</script>'''
  

    return render_template("manage_hotels.html",data=data)




@admin.route('/manage transportation_type',methods=['post','get'])
def manage_transportation_type():
    data={}


    type="select  * from transportation_type"
    data['type']=select(type)
    if 'submit' in request.form:
        type_name=request.form['type_name']
        
        
        pl="insert into transportation_type values(null,'%s')"%(type_name)
        insert(pl)
        

        return '''<script>alert("Addded :)");window.location="manage transportation_type"</script>'''
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from transportation_type where  transportation_type_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

    if 'update' in request.form:
        type_name=request.form['type_name']

        

        uu="update  transportation_type set type_name='%s' where transportation_type_id='%s' "%(type_name,n_id)
        update(uu)

        return '''<script>alert("updated");window.location="manage transportation_type_id"</script>'''
        
    

    if act=="delete":
        dele="delete from transportation_type where transportation_type_id='%s' "%(n_id)
        delete(dele)

        return '''<script>alert("deleted");window.location="/manage transportation_type"</script>'''
       
    
    

    return render_template("manage_transportation_type.html",data=data)




@admin.route('/manage_transportation_details',methods=['post','get'])
def manage_transportation_details():
    data={}


    type="select  * from  transportation_details"
    types="select  * from  transportation_details"
    place="select * from "
    data['types']=select(types)
    
    data['type']=select(type)
    if 'submit' in request.form:
        from_location=request.form['from_location']
        to_location=request.form['to_location']
        time=request.form['time']
        details=request.form['details']
        transportation_type_id=request.form['transportation_type_id']
                                            
        place_id=request.form['place_id']
        
      
        pl="insert into transportation_details values(null,'%s','%s','%s','%s','%s','%s')"%(transportation_type_id,from_location,to_location,time,details,place_id)
        insert(pl)
        

        
    
    
    
    if 'action' in request.args:
        act=request.args['action']
        n_id=request.args['id']

    else:
        act=None

    if act=="update":
        pop="select * from transportation_details where  transportation_details_id='%s'"%(n_id)
        data['up']=select(pop)
        print(data['up'])

    if 'update' in request.form:
        
        from_location=request.form['from_location']
        to_location=request.form['to_location']
        time=request.form['title']
        details=request.form['detail']
        transportation_details_id=request.form['transportation_details_id']
        place_id=request.form['place_id']

        

        uu="update  transportation_details set type_name='%s' where transportation_details_id='%s' "%(n_id)
        update(uu)

        return '''<script>alert("updated");window.location="manage_transportation_details"</script>'''
        
    

    if act=="delete":
        dele="delete from transportation_details where transportation_details_id='%s' "%(n_id)
        delete(dele)

      
       
    
    

    return render_template("manage_transportation_details.html",data=data)


































            
           

            
    
    











