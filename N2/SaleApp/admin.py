from flask_admin.theme import Bootstrap4Theme
from SaleApp import app, db
from flask_admin import Admin, AdminIndexView, expose, BaseView
from flask_admin.contrib.sqla import ModelView
from models import Category, Product
from flask_login import login_user, logout_user, current_user
from flask import redirect


class MyProductView(ModelView):
    column_list = ["id", "name", "price", "image"]
    column_searchable_list = ["name"]
    column_filters = ["name", "price"]

    def is_accessible(self) -> bool:
        return current_user.is_authenticated

class CategoryModelView(ModelView):
    form_columns = ('name', )

    def is_accessible(self) -> bool:
        return current_user.is_authenticated


class MyAdminIndexView(AdminIndexView):
    @expose('/')
    def index(self) -> str:
        return self.render('admin/index.html')


class MyLogoutView(BaseView):
    @expose("/")
    def index(self):
        logout_user()
        return redirect("/admin")

    def is_accessible(self) -> bool:
        return current_user.is_authenticated

class MyStatsView(BaseView):
    @expose("/")
    def index(self):
        return self.render("stats.html")

admin = Admin(app, name="E-COMMERCE", theme=Bootstrap4Theme(), index_view=MyAdminIndexView())
admin.add_view(CategoryModelView(Category, db.session))
admin.add_view(MyProductView(Product, db.session))
admin.add_view(MyStatsView("Thống kê"))
admin.add_view(MyLogoutView("Đăng xuất"))

