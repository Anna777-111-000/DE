# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from threading import settrace_all_threads

from django.db import models


class Categorys(models.Model):
    categoryid = models.AutoField(db_column='CategoryID', primary_key=True)  # Field name made lowercase.
    category = models.TextField(db_column='Category', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Categorys'




class Orderdetails(models.Model):
    orderdetailid = models.AutoField(db_column='OrderDetailID', primary_key=True)  # Field name made lowercase.
    count = models.IntegerField(db_column='Count', blank=True, null=True)  # Field name made lowercase.
    price = models.IntegerField(db_column='Price', blank=True, null=True)  # Field name made lowercase.
    orderid = models.ForeignKey('Orders', models.DO_NOTHING, db_column='OrderID', blank=True, null=True)  # Field name made lowercase.
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)  # Field name made lowercase.
    sizeid = models.ForeignKey('Sizes', models.DO_NOTHING, db_column='SizeID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'OrderDetails'

    def __str__(self):
        return f"{self.tovarnameid.tovarname} (Размер {self.sizeid.size}"

class Orders(models.Model):
    ordersid = models.AutoField(db_column='OrdersID', primary_key=True)  # Field name made lowercase.
    number = models.IntegerField(db_column='Number', blank=True, null=True)  # Field name made lowercase.
    date = models.TextField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    userid = models.ForeignKey('Users', models.DO_NOTHING, db_column='UserID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Orders'

    def __str__(self):
        return f"Заказы № {self.number}"


class Productions(models.Model):
    productionid = models.AutoField(db_column='ProductionID', primary_key=True)  # Field name made lowercase.
    production = models.TextField(db_column='Production', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Productions'


class Products(models.Model):
    productsid = models.AutoField(db_column='ProductsID', primary_key=True)  # Field name made lowercase.
    images = models.TextField(db_column='Images', blank=True, null=True)  # Field name made lowercase.
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)  # Field name made lowercase.
    productionid = models.ForeignKey(Productions, models.DO_NOTHING, db_column='ProductionID', blank=True, null=True)  # Field name made lowercase.
    deskription = models.TextField(db_column='Deskription', blank=True, null=True)  # Field name made lowercase.
    content = models.TextField(db_column='Content', blank=True, null=True)  # Field name made lowercase.
    price = models.IntegerField(db_column='Price', blank=True, null=True)  # Field name made lowercase.
    subcategoryid = models.ForeignKey('Subcategorys', models.DO_NOTHING, db_column='SubcategoryID', blank=True, null=True)  # Field name made lowercase.
    categoryid = models.ForeignKey(Categorys, models.DO_NOTHING, db_column='CategoryID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Products'

    @property
    def total_stock(self):
        return sum(item.count for item in self.tovarnameid.stockitems_set.all())

    @property
    def bg_color(self):
        return "#FF8080" if self.total_stock <= 3 else "white"

    @property
    def count_as_word(self):
        if self.total_stock > 5:
            return "Много"
        return "Мало"

    @property
    def sale_price(self):
        from datetime import datetime

        m = datetime.now().month - 1 or 12

        for detail in self.tovarnameid.orderdetails_set.all():
            if f".{m:02d}." in detail.orderid.date:
                return None

        return int(self.price * 0.75)




class Roles(models.Model):
    roleid = models.AutoField(db_column='RoleID', primary_key=True)  # Field name made lowercase.
    role = models.TextField(db_column='Role', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Roles'


class Sizes(models.Model):
    sizeid = models.AutoField(db_column='SizeID', primary_key=True)  # Field name made lowercase.
    size = models.FloatField(db_column='Size', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Sizes'


class Stockitems(models.Model):
    stockitemsid = models.AutoField(db_column='StockItemsID', primary_key=True)  # Field name made lowercase.
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)  # Field name made lowercase.
    sizeid = models.ForeignKey(Sizes, models.DO_NOTHING, db_column='SizeID', blank=True, null=True)  # Field name made lowercase.
    count = models.IntegerField(db_column='Count', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'StockItems'


class Subcategorys(models.Model):
    subcategoryid = models.AutoField(db_column='SubcategoryID', primary_key=True)  # Field name made lowercase.
    subcategory = models.TextField(db_column='Subcategory', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Subcategorys'


class Tovarnames(models.Model):
    tovarnameid = models.AutoField(db_column='TovarNameID', primary_key=True)  # Field name made lowercase.
    tovarname = models.TextField(db_column='TovarName', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'TovarNames'


class Users(models.Model):
    userid = models.AutoField(db_column='UserID', primary_key=True)  # Field name made lowercase.
    ferstname = models.TextField(db_column='Ferstname', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', blank=True, null=True)  # Field name made lowercase.
    surname = models.TextField(db_column='Surname', blank=True, null=True)  # Field name made lowercase.
    login = models.TextField(db_column='Login', blank=True, null=True)  # Field name made lowercase.
    roleid = models.ForeignKey(Roles, models.DO_NOTHING, db_column='RoleID', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Users'

    def __str__(self):
        return f"{self.ferstname} {self.name} {self.surname}"
