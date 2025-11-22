from django.db import models
from django.utils.text import slugify









class Employees(models.Model):
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    title = models.CharField(max_length=50)
    title_of_courtesy = models.CharField(max_length=50)
    birth_date = models.DateTimeField()
    hire_date = models.DateTimeField()
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    region = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    home_phone = models.CharField(max_length=50)
    extension = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='photo/%Y/%m/%d' , null=True, blank=True)
    notes = models.CharField(max_length=50)

    slug = models.SlugField(unique=True, blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title




class Customers(models.Model):
    company_name = models.CharField(max_length=50)
    contact_name = models.CharField(max_length=50)
    contact_title = models.CharField(max_length=50)
    addres = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    region = models.CharField(max_length=50)
    postal_code = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    phone = models.CharField(max_length=17)
    fax = models.CharField(max_length=50)


    slug = models.SlugField(unique=True, blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug = slugify(self.company_name)# bu joyda agar swagerda slug berilmasa avtomatik slug company_name boaldiq
        super().save(*args, **kwargs)


    def __str__(self):
        return self.company_name




class Orders(models.Model):
    customer = models.ForeignKey(Customers ,on_delete=models.CASCADE)
    employee = models.ForeignKey(Employees,on_delete=models.CASCADE)
    order_date = models.DateTimeField()
    required_date = models.DateTimeField()
    shipped_date = models.DateTimeField()
    ship_via = models.IntegerField()
    freight = models.IntegerField()
    ship_name = models.CharField(max_length=50)
    ship_addres = models.CharField(max_length=50)
    ship_city = models.CharField(max_length=50)
    ship_region = models.CharField(max_length=50)
    ship_postal_code = models.CharField(max_length=50)
    ship_country = models.CharField(max_length=50)


    # shu jadvalga slug qo'shadi
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        # Agar slug bo‘lmasa (ya’ni bo‘sh bo‘lsa)
        # — unda slugni yaratiladi .
        if not self.slug:
            # Bu slug yaratadigan joy.
            self.slug = slugify(self.ship_name)

        super().save(*args, **kwargs)


    def __str__(self):
        return self.ship_name



