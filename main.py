# import flask and render_template from flask and import sqlite3
# os library for image path
# import concurrent.futures
import os
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import smtplib


def get_connection():
    global conn
    conn = sqlite3.connect("fluffpup.db")


app = Flask(__name__)
app.secret_key = "abc"


# app route for the home page
@app.route("/")
def webpage():
    return render_template("index.html")


# app route for adoption application
@app.route("/<int:id>/application/")
def application(id):
    get_connection()
    rows = conn.execute("select * from dogs where id = ?", (id,)).fetchone()
    return render_template("application_form.html", rows=rows)


# route for donation page
@app.route("/donate/")
def donate():
    return render_template("donate.html")


# admin login page
@app.route("/administrator/")
def open_admin():
    return render_template("admin_login.html")


# information of new dog that is to be put up for adoption
@app.route("/information/")
def dog_info():
    return render_template("dog_forms.html")


# route for parents shop
@app.route("/pawrents/")
def shop_parents():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PARENTS").fetchall()
    return render_template("pawrents.html", rows=rows)


@app.route("/adopt_fluff/")
def adopt_fluff():
    get_connection()
    rows = conn.execute("select * from dogs").fetchall()

    return render_template("adopt_fluff.html", rows=rows)


@app.route("/rescue_center/")
def rescue_center():
    get_connection()
    rows = conn.execute("select * from CENTER").fetchall()
    return render_template("rescue_center.html", rows=rows)


# route for dogs shop
@app.route("/shop_dogs/")
def shop_dogs():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PETS").fetchall()
    return render_template("shop_dogs.html", rows=rows)


# route for add products in shop
@app.route("/shop/")
def product_info():
    return render_template("shop_forms.html")


# route for rescue forms
@app.route("/rescue_centers_info/")
def center_info():
    return render_template("rescue_center_forms.html")


# admin page
@app.route("/welcome_admin/", methods=['GET', 'POST'])
def welcome_admin():
    username = request.form['username']
    password = int(request.form['pass'])
    get_connection()
    row = conn.execute(f"select * from admin_login where username = ? and password = ?",
                       (username, password,)).fetchone()
    if username is not None and password is not None:
        session['user'] = username
        if username == row[0] and password == row[1]:
            return render_template("Welcome Admin.html")
        elif username != row[0] or password != row[1]:
            return render_template("index.html")


# admin logout
@app.route("/admin_logout/")
def admin_logout():
    session.pop('user', None)
    return redirect(url_for('webpage'))


# submitted application data
@app.route("/s_application/", methods=['GET', 'POST'])
def submitted_application():
    image_file = request.files['sign']
    fname = secure_filename(image_file.filename)
    file_path = os.path.join("static/images/", fname)
    image_file.save(file_path)
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    city = request.form['city']
    state = request.form['state']
    zip = request.form['zip']
    cell = request.form['cell']
    occupation = request.form['occupation']
    dog_name = request.form['dog_name']
    dog_home_alone = request.form['hours']
    adults = request.form['adult_no']
    children = request.form['child_no']
    d_license = request.form['d_license']
    get_connection()
    conn.execute("insert into SUBMITTED_APPLICATION"
                 "(NAME,E_MAIL,ADDRESS,CITY,STATE,ZIP,CELL,OCCUPATION,DOG_NAME,"
                 "DOG_HOME_ALONE,ADULTS,CHILDREN,D_LICENSE,SIGN) "
                 "values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)"
                 , (name, email, address, city, state, zip, cell, occupation, dog_name,
                    dog_home_alone, adults, children, d_license, fname))
    conn.commit()
    myemail = "fluffpups996@gmail.com"
    to_add = email
    mypass = "jpdc zsbe fpgz ghsu"  # jpdc zsbe fpgz ghsu

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(myemail, mypass)
        connection.sendmail(
            from_addr=myemail,
            to_addrs=to_add,
            msg=f"Subject: Application Submitted \n\n\n\n\n\n\n Your application for the adoption of {dog_name} has been submitted."
        )
    result = "Your application has been submitted!"
    return render_template('untitled.html', result=result)


@app.route("/adoption_requests/")
def adoption_requests():
    get_connection()
    rows = conn.execute("select * from SUBMITTED_APPLICATION").fetchall()
    return render_template("adoption_requests.html", rows=rows)


@app.route("/donate_via_cc/")
def donate_cc():
    get_connection()
    rows = conn.execute("select * from DONATE_FORM").fetchall()
    conn.commit()
    return render_template("credit_card.html", rows=rows)


@app.route("/buy_parent_products/")
def buy_parents():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PARENTS").fetchone()
    return render_template("buy_parents_products_form.html", rows=rows)


@app.route("/buy_pet_products/")
def buy_pet():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PETS").fetchone()
    return render_template("buy_pet_products.html", rows=rows)


@app.route("/untitled2/", methods=['GET', 'POST'])
def untitled2():
    p_name = request.form['p_name']
    price = request.form['price']
    f_name = request.form['f_name']
    l_name = request.form['l_name']
    s_address = request.form['address']
    email = request.form['email']
    c_number = request.form['c_number']
    c_date = request.form['e_date']
    cvv = request.form['cvv']
    get_connection()
    conn.execute(
        "insert into BUY(PRODUCT_NAME,PRICE,F_NAME,L_NAME,ADDRESS,EM_AIL,C_NUMBER,CEXPIRY,CVV) values(?,?,?,?,?,?,?,"
        "?,?)",
        (p_name, price, f_name, l_name, s_address, email, c_number, c_date, cvv))
    conn.commit()
    result = "Thankyou for buying our product!"
    myemail = "fluffpups996@gmail.com"
    to_add = email
    mypass = "jpdc zsbe fpgz ghsu"

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(myemail, mypass)
        connection.sendmail(
            from_addr=myemail,
            to_addrs=to_add,
            msg=f"Subject : Thank You! \n\n\n\n\n\n\n Thank you for buying our product. "
                f"All the profits made from these purchases aid us in our cause of improving the conditions of"
                f" our Fluffs and also helps us in spreading our net wide and sheltering more and more dogs in need.")
    return render_template("WHAT.html", result=result)


@app.route("/untitled3/", methods=['GET', 'POST'])
def untitled3():
    p_name = request.form['p_name']
    price = request.form['price']
    f_name = request.form['f_name']
    l_name = request.form['l_name']
    s_address = request.form['address']
    email = request.form['email']
    c_number = request.form['c_number']
    c_date = request.form['e_date']
    cvv = request.form['cvv']
    get_connection()
    conn.execute(
        "insert into BUY_PET(PRODUCT_NAME,PRICE,F_NAME,L_NAME,ADDRESS,EM_AIL,C_NUMBER,CEXPIRY,CVV) values(?,?,?,?,?,"
        "?,?,?,?)",
        (p_name, price, f_name, l_name, s_address, email, c_number, c_date, cvv))
    conn.commit()
    result = "Thankyou for buying our product!"
    myemail = "fluffpups996@gmail.com"
    to_add = email
    mypass = "jpdc zsbe fpgz ghsu"

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(myemail, mypass)
        connection.sendmail(
            from_addr=myemail,
            to_addrs=to_add,
            msg=f"Subject : Thank You! \n\n\n\n\n\n\n Thank you for buying our product. All the profits made from "
                f"these purchases aid us in our cause of improving the conditions of our Fluffs and also helps us in "
                f"spreading our net wide and sheltering more and more dogs in need.")
    return render_template("WHAT.html", result=result)


@app.route("/donation_details/")
def donation_details():
    return render_template("donation_credit_card_page2.html")


@app.route("/email/", methods=['GET', 'POST'])
def email():
    f_name = request.form['fname']
    l_name = request.form['lname']
    email = request.form['email']
    get_connection()
    conn.execute("insert into EMAIL(F_NAME,L_NAME,EMAIL) values (?,?,?)", (f_name, l_name, email))
    conn.commit()
    myemail = "fluffpups996@gmail.com"
    to_add = email
    mypass = "jpdc zsbe fpgz ghsu"
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(myemail, mypass)
        connection.sendmail(
            from_addr=myemail,
            to_addrs=to_add,
            msg=f"Subject: Added to mailing list \n\n\n\n\n\n\n\n\n You have been added to our mailing list. Thankyou "
                f"for joing our world!"
        )
    return render_template("email.html")


@app.route("/details/", methods=['GET', 'POST'])
def details():
    # donation = request.form['donation']
    # amount = request.form['donation_level']
    user_amount = request.form['self_value']
    get_connection()
    conn.execute("insert into DONATE_FREQ(CUSTOM) values(?)", (user_amount,))
    conn.commit()
    return render_template("donate_form_cc.html", user_amount=user_amount)


@app.route("/untitled/", methods=['GET', 'POST'])
def donate_form_cc():
    f_name = request.form['f_name']
    l_name = request.form['l_name']
    email = request.form['email']
    phone = request.form['phone_number']
    address = request.form['address']
    city = request.form['city']
    state = request.form['state']
    postal_code = request.form['postal_code']
    country = request.form['country']
    card_no = request.form['c_number']
    expiry_date = request.form['c_date']
    cvv = request.form['cvv']
    amount = request.form['custom']
    get_connection()
    conn.execute(
        "insert into DONATE_FORM(F_NAME,L_NAME,E_MAIL,PHONE,ADDRESS,CITY,STATE,POSTAL_CODE,COUNTRY,C_NUMBER,"
        "EXPIRY_DATE,CVV,DONATE_AMOUNT) values (?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (f_name, l_name, email, phone, address, city, state, postal_code, country, card_no, expiry_date, cvv, amount))
    conn.commit()
    rows = conn.execute("select * from DONATE_FORM").fetchall()
    result = "Your donation has been completed!\n\n\n\n\n\n\n\n\n" \
             "Thank You!!"
    return render_template("untitled.html", result=result, rows=rows)


# add the new dog up for adoption on the adoption page
@app.route("/add_dog/", methods=['GET', 'POST'])
def add_dog():
    image_file = request.files['dog_pic']
    fname = secure_filename(image_file.filename)
    file_path = os.path.join("static/images/", fname)
    image_file.save(file_path)
    dog_name = request.form['dog_name']
    dog_type = request.form['dog_type']
    dog_age = request.form['dog_age']
    dog_weight = request.form['dog_weight']
    dog_inform = request.form['dog_inform']
    get_connection()
    conn.execute("insert into dogs(NAME, TYPE, AGE, WEIGHT, INFO, PICTURES) values (?,?,?,?,?,?)",
                 (dog_name, dog_type, dog_age, dog_weight, dog_inform, fname))
    conn.commit()
    return render_template("dog_forms.html")


# manage dogs table
@app.route("/manage_dogs/")
def manage_dogs():
    get_connection()
    rows = conn.execute("select * from DOGS").fetchall()
    return render_template("manage_dog_details.html", rows=rows)


# delete a dog
@app.route("/<int:id>/delete_dogs")
def delete_dog(id):
    get_connection()
    conn.execute("delete from DOGS where id =?", (id,))
    conn.commit()
    return redirect(url_for('manage_dogs'))


# edit the dog data for adoption
@app.route("/<int:id>/edit_dogs")
def edit_dog(id):
    get_connection()
    rows = conn.execute("select * from DOGS where id = ?", (id,)).fetchone()
    return render_template("update_dog_details.html", rows=rows)


# update the dog data for dog adoption
@app.route("/update_data/", methods=['GET', 'POST'])
def update_dog():
    id = request.form['id']
    name = request.form['name']
    type = request.form['type']
    age = request.form['age']
    weight = request.form['weight']
    info = request.form['info']
    picture = request.form['picture']
    get_connection()
    conn.execute("update DOGS set name=?,type=?,age=?,weight=?,info = ?,pictures=? where id=?",
                 (name, type, age, weight, info, picture, id,))
    conn.commit()
    return redirect(url_for('manage_dogs'))


# manage shop products for parents
@app.route("/manage_p_products/")
def manage_p_products():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PARENTS").fetchall()
    return render_template("manage_parents_shop.html", rows=rows)


# delete shop products for parents
@app.route("/<int:id>/delete_p_product")
def delete_p_product(id):
    get_connection()
    conn.execute("delete from PRODUCT_PARENTS where id =?", (id,))
    conn.commit()
    return redirect(url_for('manage_p_products'))


# edit products for the parent shop
@app.route("/<int:id>/edit_p_product")
def edit_p_product(id):
    get_connection()
    rows = conn.execute("select * from PRODUCT_PARENTS where id = ?", (id,)).fetchone()
    return render_template("update_p_products.html", rows=rows)


# update the products in the shop for parents
@app.route("/update_parents_products/", methods=['GET', 'POST'])
def update_p_products():
    id = request.form['id']
    name = request.form['name']
    description = request.form['descript']
    price = request.form['price']
    picture = request.form['picture']
    get_connection()
    conn.execute("update PRODUCT_PARENTS set name=?,description=?,price=?,picture=? where id=?",
                 (name, description, price, picture, id,))
    conn.commit()
    return redirect(url_for('manage_p_products'))


# manage pet shop
@app.route("/manage_pets_products/")
def manage_pets_products():
    get_connection()
    rows = conn.execute("select * from PRODUCT_PETS").fetchall()
    return render_template("manage_pets_shop.html", rows=rows)


# delete products for the pet shop
@app.route("/<int:id>/delete_pet_product")
def delete_pet_product(id):
    get_connection()
    conn.execute("delete from PRODUCT_PETS where id = ?", (id,))
    conn.commit()
    return redirect(url_for('manage_pets_products'))


# edit pet products for shop
@app.route("/<int:id>/edit_pet_product")
def edit_pet_product(id):
    get_connection()
    rows = conn.execute("select * from PRODUCT_PETS where id = ?", (id,)).fetchone()
    return render_template("update_pet_products.html", rows=rows)


# update product in shop for pets
@app.route("/update_pet_products/", methods=['GET', 'POST'])
def update_pet_products():
    id = request.form['id']
    name = request.form['name']
    description = request.form['descript']
    price = request.form['price']
    picture = request.form['picture']
    get_connection()
    conn.execute("update PRODUCT_PETS set name=?,description=?,price=?,picture=? where id=?",
                 (name, description, price, picture, id,))
    conn.commit()
    return redirect(url_for('manage_pets_products'))


# add products for parents shop
@app.route("/shop_parents/", methods=['GET', 'POST'])
def parents():
    image_file = request.files['product_pic_parents']
    fname = secure_filename(image_file.filename)
    file_path = os.path.join("static/images/", fname)
    image_file.save(file_path)
    product_n_parents = request.form['product_n_parents']
    product_info_parents = request.form['product_info_parents']
    product_p_parents = request.form['product_p_parents']
    get_connection()
    conn.execute("insert into PRODUCT_PARENTS(NAME, DESCRIPTION, PRICE, PICTURE) values(?,?,?,?)",
                 (product_n_parents, product_info_parents, product_p_parents, fname))
    conn.commit()
    return render_template("shop_forms.html")


# add products for dogs shop
@app.route("/shop_pets/", methods=['GET', 'POST'])
def dogs():
    image_file = request.files['product_pic_pets']
    fname = secure_filename(image_file.filename)
    file_path = os.path.join("static/images/", fname)
    image_file.save(file_path)
    product_n_pets = request.form['product_n_pets']
    product_info_pets = request.form['product_info_pets']
    product_p_pets = request.form['product_p_pets']
    get_connection()
    conn.execute("insert into PRODUCT_PETS(NAME, DESCRIPTION, PRICE, PICTURE) values(?,?,?,?)",
                 (product_n_pets, product_info_pets, product_p_pets, fname))
    conn.commit()
    return render_template("shop_forms.html")


# ADD RESCUE CENTERS
@app.route("/add_rescue_centers/", methods=['GET', 'POST'])
def add_rescue_centers():
    image_file = request.files['center_pic']
    fname = secure_filename(image_file.filename)
    file_path = os.path.join("static/images/", fname)
    image_file.save(file_path)
    center_name = request.form['center_name']
    city = request.form['city']
    current_dogs = request.form['current_dogs']
    cell = request.form['cell']
    center_descript = request.form['center_descript']
    get_connection()
    conn.execute("insert into CENTER(NAME, CITY,DOG_NUMBERS,CELL,DESCRIPTION, PICTURE) values (?,?,?,?,?,?)",
                 (center_name, city, current_dogs, cell, center_descript, fname))
    conn.commit()
    return render_template("rescue_center_forms.html")


# manage rescue centers
@app.route("/manage_rescue_centers/")
def manage_rescue_centers():
    get_connection()
    rows = conn.execute("select * from CENTER").fetchall()
    return render_template("manage_rescue_centers.html", rows=rows)


# delete a center
@app.route("/<int:id>/delete_center")
def delete_center(id):
    get_connection()
    conn.execute("delete from CENTER where id = ?", (id,))
    conn.commit()
    return redirect(url_for('manage_rescue_centers'))


# edit a center
@app.route("/<int:id>/edit_center")
def edit_center(id):
    get_connection()
    rows = conn.execute("select * from CENTER where id = ?", (id,)).fetchone()
    return render_template("update_center.html", rows=rows)


# update a center
@app.route("/update_center/", methods=['GET', 'POST'])
def update_center():
    id = request.form['id']
    name = request.form['name']
    city = request.form['city']
    no_dogs = request.form['no_dogs']
    cell = request.form['cell']
    description = request.form['descript']
    picture = request.form['picture']
    get_connection()
    conn.execute("update CENTER set name=?,city=?,dog_numbers=?,cell=?,description=?,picture=? where id=?",
                 (name, city, no_dogs, cell, description, picture, id,))
    conn.commit()
    return redirect(url_for('manage_rescue_centers'))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
