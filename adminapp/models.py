from django.db import models
# Create your models here.
class course(models.Model):
    courseid=models.AutoField(primary_key=True)
    categorg=models.CharField(max_length=45)
    coursename=models.CharField(max_length=45)
    duration=models.CharField(max_length=7)
    fees=models.BigIntegerField()
    Coursedetails=models.CharField(max_length=80)

class addbatch(models.Model):
    # courseid=models.ForeignKey("course",on_delete=models.CASCADE)
    courseid= models.ForeignKey(course, on_delete=models.CASCADE)
    batchid=models.AutoField(primary_key=True)
    batchtitle=models.CharField(max_length=35)
    startdate=models.CharField(max_length=20)
    batchtiming=models.CharField(max_length=30)
    Instructorname=models.CharField(max_length=30)
    batchstatus = models.IntegerField(default=1)



class PDFUpload(models.Model):
    title = models.CharField(max_length=255)
    pdf_file = models.FileField(upload_to='pdfs/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



class instructor(models.Model):
    instructorid=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    moblie=models.BigIntegerField()
    email=models.CharField(max_length=40)
    specialization=models.CharField(max_length=50)
    experience=models.CharField(max_length=40)
    address=models.CharField(max_length=200)
    