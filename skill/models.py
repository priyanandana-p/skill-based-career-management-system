from django.db import models

# Create your models here.
class register(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100,unique=True)
    password=models.CharField(max_length=100)   
    phnumber=models.IntegerField()
    currentaddress = models.CharField(max_length=100, null=True, blank=True)
    dateofbirth = models.CharField(max_length=100, null=True, blank=True)
    highestqualification = models.CharField(max_length=100, null=True, blank=True)
    fieldofstudy = models.CharField(max_length=100, null=True, blank=True)
    institutename = models.CharField(max_length=100, null=True, blank=True)
    yearofgraduation = models.CharField(max_length=100, null=True, blank=True)
    jobtitle = models.CharField(max_length=100, null=True, blank=True)
    companyname = models.CharField(max_length=100, null=True, blank=True)
    startdate = models.CharField(max_length=100, null=True, blank=True)
    enddate = models.CharField(max_length=100, null=True, blank=True)
    listskills = models.CharField(max_length=100, null=True, blank=True)
    proficiencylevel = models.CharField(max_length=100, null=True, blank=True)
    preferredjob = models.CharField(max_length=100, null=True, blank=True)
    desiredjoblocation = models.CharField(max_length=100, null=True, blank=True)
    employmenttype = models.CharField(max_length=100, null=True, blank=True)
    expectedsalary = models.CharField(max_length=100, null=True, blank=True)
    availabilitytojoin = models.CharField(max_length=100, null=True, blank=True)
class Job(models.Model):
    jobtitle=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    salary=models.IntegerField()
    company=models.CharField(max_length=100)
    startdate=models.DateField()
    Enddate=models.DateField()
    jobdescription=models.CharField(max_length=100)

class exam(models.Model):
    examname=models.CharField(max_length=100)
    skillname=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    startdate=models.DateField()
    Enddate=models.DateField()
    totalmarks=models.IntegerField()
    duration=models.IntegerField()
    category = models.CharField(max_length=20,null=True,blank=True,choices=(('Technical skills','Technical skills'),('Analytical skills','Analytical skills'),('Business skills','Business skills'),('Creative skills','Creative skills'),('Medical skills','Medical skills'),('Leadership Skills','Leadership Skills'),('Communication Skills','Communication Skills'),('Marketing Skills','Marketing Skills'),('Training Skills','Training Skills')))
class JobAdmin(models.Model):
    jobtitle = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    startdate = models.DateField()
    enddate = models.DateField()

    def __str__(self):
        return self.jobtitle
class CareerRecommender(models.Model):
    category = models.CharField(max_length=20,null=True,blank=True,choices=(('Technical skills','Technical skills'),
    ('Analytical skills','Analytical skills'),
    ('Business skills','Business skills'),
    ('Creative skills','Creative skills'),
    ('Medical skills','Medical skills'),
    ('Leadership Skills','Leadership Skills'),
    ('Communication Skills','Communication Skills'),
    ('Marketing Skills','Marketing Skills'),
    ('Training Skills','Training Skills')))
    email=models.EmailField(null=True,blank=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Feedback(models.Model):
    name=models.CharField(max_length=100)
    feedback=models.CharField(max_length=100)
    rate=models.IntegerField()


class Question(models.Model):
    exam = models.ForeignKey(exam, on_delete=models.CASCADE)
    question_text = models.CharField(max_length=255)

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

class UserExamResult(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    exam = models.ForeignKey(exam, on_delete=models.CASCADE)
    score = models.IntegerField()
    date_taken = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.exam.examname} - {self.score}%"
    
class UserSkillProgress(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    skill_name = models.CharField(max_length=100)
    progress_percentage = models.FloatField(default=0)

    def __str__(self):
        return f"{self.user.name} - {self.skill_name} - {self.progress_percentage}%"


class Subscription(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    razorpay_order_id = models.CharField(max_length=255, unique=True)
    razorpay_payment_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_signature = models.CharField(max_length=255, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.status}"

class AppliedJob(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[("Pending", "Pending"), ("Accepted", "Accepted"), ("Rejected", "Rejected")],
        default="Pending"
    )

    def __str__(self):
        return f"{self.user.name} applied for {self.job.jobtitle}"
    
class Notification(models.Model):
    user = models.ForeignKey(CareerRecommender, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    notification_type = models.CharField(max_length=50, choices=[('Info', 'Info'), ('Job', 'Job'), ('Exam', 'Exam')])
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification: {self.title} for {self.user.username}"
    

    





