from django.contrib import messages
from django.shortcuts import render, HttpResponse, redirect,get_object_or_404
from . import models
from django.core.mail import send_mail 
from django.conf import settings

# Create your views here.
def index(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'home.html')

def Register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phnumber = request.POST.get('phnumber')
        password = request.POST.get('password')
        if models.register.objects.filter(email=email).exists():
            alert = "<script>alert('email already exists');window.location.href='/register/';</script>"
            return HttpResponse(alert)
        else:
            usr = models.register(name=name, email=email, phnumber=phnumber, password=password).save()

            return redirect('login')
    else:
        return render(request, 'register.html')

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            usr = models.register.objects.get(email=email, password=password)
            request.session['email'] = email
            alert = "<script>alert('Login Successful');window.location.href='/home/';</script>"
            return HttpResponse(alert)
        except Exception as e:
            print(e)
            alert = "<script>alert('invalid email or password');window.location.href='/login/';</script>"
            return HttpResponse(alert)
    else:
        return render(request, 'login.html')

# def profile(request):
#     if 'email' in request.session:
#         email = request.session['email']
#         try:
#             user = models.register.objects.get(email=email)
#         except models.register.DoesNotExist:
#             raise Http404("User not found")
#         return render(request, 'profile.html', {'user': user})
#     else:
#         return redirect('login')

def edit(request):
    if 'email' in request.session:
        email = request.session['email']
        user = models.register.objects.get(email=email)
        if request.method == 'POST':
            name = request.POST.get('name')
            phnumber = request.POST.get('phone')
            password = request.POST.get('password')
            image = request.FILES.get('image')

            user.name = name
            user.phnumber = phnumber
            user.password = password
            if image:
                user.image = image
            user.save()
            return redirect('profile')
        else:
            return render(request, 'edit.html', {'user': user})
    else:
        return redirect('login')

def logout(request):
    request.session.flush()
    return render(request, 'index.html')


def userlist(request):
    user = models.register.objects.all()
    return render(request, 'userlist.html', {'user': user})

def deleteuser(request, id):
    data = models.register.objects.get(id=id)
    data.delete()
    return redirect('userlist')

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Replace these credentials with your actual admin credentials
        admin_username = "admin"
        admin_password = "admin123"

        if username == admin_username and password == admin_password:
            # Clear user session data to avoid conflicts
            if 'email' in request.session:
                del request.session['email']
            
            # Set admin session
            request.session['admin'] = username
            print("Session set:", request.session.get('admin'))
            messages.success(request, "Admin login successful!")
            return redirect('dashboard')  # Use 'admin_dashboard' here
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('admin_login')
    return render(request, 'admin_login.html')

def admin_logout(request):
    if 'admin' in request.session:
        del request.session['admin']
    messages.success(request, "Admin logged out successfully.")
    return redirect('admin_login')

# Admin Dashboard
def dashboard(request):
    if 'admin' in request.session:  # Check admin session
        users = models.register.objects.all()  # Example logic
        return render(request, 'dashboard.html', {'users': users})
    else:
        return redirect('admin_login')  # Redirect if not logged in as admin


def career(request):
    return render(request, 'career.html')

def job_list(request):
    job = models.Job.objects.all()
    return render(request, 'job_list.html', {'job': job})
    

def userdetails(request):
    if request.method == 'POST':
        # Collecting form data
        full_name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        dob = request.POST.get('dob')
        qualification = request.POST.get('qualification')
        field = request.POST.get('field')
        university = request.POST.get('university')
        graduation_year = request.POST.get('graduation')

        # Work Experience (multiple entries)
        job_titles = request.POST.getlist('job_title[]')
        companies = request.POST.getlist('company[]')
        start_dates = request.POST.getlist('start_date[]')
        end_dates = request.POST.getlist('end_date[]')

        # Skills and preferences
        skills = request.POST.get('skills')
        proficiency = request.POST.get('proficiency')
        job_role = request.POST.get('job_role')
        job_location = request.POST.get('job_location')
        employment_type = request.POST.get('employment_type')
        expected_salary = request.POST.get('expected_salary')

        

        # Additional Information
        availability = request.POST.get('availability')

        # Here, you can process the data or save it to the database
        print(f"Name: {full_name}, Email: {email}, Skills: {skills}")

        # Response (you can render a thank-you page or redirect)
        return HttpResponse("Form submitted successfully!")

    return render(request, 'userdetails.html')

def Profile(request):
    if 'email' in request.session:
        email = request.session['email']
        print(email)
        try:
            us = models.register.objects.get(email=email)
            # prf = models.register.objects.filter(email=us.email)
            return render(request, 'profile.html', {'user': us})
        except models.register.DoesNotExist:
            alert = "<script>alert('User not found. Please log in again.');window.location.href = '/login/';</script>"
            return HttpResponse(alert)
    else:
        return redirect('login')
def create_job(request):
   if request.method == 'POST':

    
       # Save POST data into variables
       job_title = request.POST.get('jobtitle')
       location = request.POST.get('location')
       salary = request.POST.get('salary')
       company = request.POST.get('company')
       start_date = request.POST.get('startdate')
       end_date = request.POST.get('Enddate')
       job_description = request.POST.get('jobdescription')
       try:
       # Save variables to database
            job = models.Job.objects.create(
                jobtitle=job_title,
                location=location,
                salary=salary,
                company=company,
                startdate=start_date,
                Enddate=end_date,
                jobdescription=job_description
            )
            subject = 'New Job Opportunity Posted'
            message = (
                f'**New Job Alert!**\n\n'
                f'**Job Title:** {job_title}\n'
                f'**Company:** {company}\n'
                f'**Location:** {location}\n'
                f'**Salary:** {salary}\n'
                f'**Start Date:** {start_date}\n'
                f'**End Date (Application Deadline):** {end_date}\n\n'
                f'**Job Description:**\n{job_description}\n\n'
                f'Apply now before the deadline!'
            )

            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [
            user.email for user in models.register.objects.all()    
        ]
            send_mail(subject, message, from_email, recipient_list)
            return redirect('job_listadmin')

       except Exception as e:
            print('unsuccess',e)
            alert = "<script>alert('An unexpected error occcured!! Tru again later..');window.location.href='/dashboard/';</script>"
            return HttpResponse(alert)
   
   return render(request, 'career.html')


def edit_job(request, job_id):
    job = models.Job.objects.get(id=job_id)
    
    if request.method == 'POST':
        job.jobtitle = request.POST.get('jobtitle')
        job.location = request.POST.get('location')
        job.salary = request.POST.get('salary')
        job.company = request.POST.get('company')
        job.startdate = request.POST.get('startdate')
        job.Enddate = request.POST.get('Enddate')
        job.jobdescription = request.POST.get('jobdescription')
        job.save()
        return redirect('job_list')
    
    return render(request, 'edit_job.html', {'job': job})

def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    job.delete()
    return redirect('job_list')






from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import register

def edit_user_details(request):
    user_id = request.session.get('email')  # Fetch user ID from session
    if not user_id:
        return JsonResponse({"error": "User not logged in"}, status=403)

    user = register.objects.get(email=user_id)  # Get user instance

    if request.method == "POST":
        user.name = request.POST.get("name", user.name)
        user.email = request.POST.get("email", user.email)
        user.password = request.POST.get("password", user.password)
        user.phnumber = request.POST.get("phnumber", user.phnumber)
        user.currentaddress = request.POST.get("currentaddress", user.currentaddress)
        user.dateofbirth = request.POST.get("dateofbirth", user.dateofbirth)
        user.highestqualification = request.POST.get("highestqualification", user.highestqualification)
        user.fieldofstudy = request.POST.get("fieldofstudy", user.fieldofstudy)
        user.institutename = request.POST.get("institutename", user.institutename)
        user.yearofgraduation = request.POST.get("yearofgraduation", user.yearofgraduation)
        user.jobtitle = request.POST.get("jobtitle", user.jobtitle)
        user.companyname = request.POST.get("companyname", user.companyname)
        user.startdate = request.POST.get("startdate", user.startdate)
        user.enddate = request.POST.get("enddate", user.enddate)
        user.listskills = request.POST.get("listskills", user.listskills)
        user.proficiencylevel = request.POST.get("proficiencylevel", user.proficiencylevel)
        user.preferredjob = request.POST.get("preferredjob", user.preferredjob)
        user.desiredjoblocation = request.POST.get("desiredjoblocation", user.desiredjoblocation)
        user.employmenttype = request.POST.get("employmenttype", user.employmenttype)
        user.expectedsalary = request.POST.get("expectedsalary", user.expectedsalary)
        user.availabilitytojoin = request.POST.get("availabilitytojoin", user.availabilitytojoin)

        user.save()
        alert = "<script>alert('Profile updated successfully');window.location.href='/profile/';</script>"
        return HttpResponse(alert)

    return render(request, "edit_user.html", {"user": user})

def cr_dashboard(request):
    return render(request, 'cr_dashboard.html')


from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from . import models  

def save_exam(request):
    if request.method == "POST":
        examname = request.POST['examname']
        skillname = request.POST['skillname']
        description = request.POST['description']
        startdate = request.POST['startdate']
        enddate = request.POST['Enddate']
        totalmarks = request.POST['totalmarks']
        duration = request.POST['duration']
        category = request.POST.get('category')

        # Save new exam to the database
        new_exam = models.exam(
            examname=examname,
            skillname=skillname,
            description=description,
            startdate=startdate,
            Enddate=enddate,
            totalmarks=totalmarks,
            duration=duration,
            category=category
        )
        new_exam.save()

        # Prepare email notification
        subject = 'New Exam Available: {}'.format(examname)
        message = (
            f'**New Exam Alert!**\n\n'
            f'An exciting new exam has been added to the system:\n\n'
            f'**Exam Name:** {examname}\n'
            f'**Skill Name:** {skillname}\n'
            f'**Category:** {category}\n'
            f'**Description:** {description}\n'
            f'**Start Date:** {startdate}\n'
            f'**End Date:** {enddate}\n'
            f'**Total Marks:** {totalmarks}\n'
            f'**Duration:** {duration} minutes\n\n'
            f'Register now and take the exam before the deadline!'
        )

        from_email = settings.DEFAULT_FROM_EMAIL
        recipient_list = [user.email for user in models.register.objects.all()]

        # Send email to all registered users
        send_mail(subject, message, from_email, recipient_list, fail_silently=True)

        return redirect('add_questions', exam_id=new_exam.id)

    return render(request, 'exam_form.html')
 

def category_list(request):
    categories = ['Technical skills', 'Analytical skills', 'Business skills', 'Creative skills', 'Medical skills','Leadership Skills','Communication Skills','Marketing Skills','Training Skills']
    return render(request, 'category_list.html', {'categories': categories})


def exam_list(request, category):
    exams = models.exam.objects.filter(category=category)  # Fetch exams for the selected category
    return render(request, 'exam_list.html', {'exams': exams, 'category': category})

def job_listadmin(request):
    jobs = models.Job.objects.all()
    return render(request, 'job_listadmin.html', {'job': jobs})

def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.method == 'POST':
        job.jobtitle = request.POST['jobtitle']
        job.company = request.POST['company']
        job.location = request.POST['location']
        job.salary = request.POST['salary']
        job.startdate = request.POST['startdate']
        job.Enddate = request.POST['enddate']
        job.save()
        return redirect('job_listadmin')
    return render(request, 'edit_job.html', {'job': job})

def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    job.delete()
    return redirect('job_listadmin')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.hashers import make_password
from .models import CareerRecommender

def add_career_recommender(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")  # Assuming email is provided
        category = request.POST.get("category")  # Get category from form

        # Check if username already exists
        if CareerRecommender.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("add_career_recommender")

        # Save new CareerRecommender with hashed password
        new_user = CareerRecommender(
            username=username,
            password=password,  # Securely hash password
            email=email,
            category=category
        )
        new_user.save()

        # Send email with credentials
        subject = "Your Career Recommender Login Credentials"
        message = (
            f"Hello {username},\n\n"
            f"Your Career Recommender account has been created.\n\n"
            f"Category: {category}\n"
            f"Username: {username}\n"
            f"Password: {password}\n\n"
            f"Please keep your credentials secure."
        )
        from_email = settings.DEFAULT_FROM_EMAIL
        send_mail(subject, message, from_email, [email])

        messages.success(request, "Career Recommender added successfully! Credentials sent via email.")
        return redirect("dashboard")  # Redirect admin after success

    categories = [
        'Technical skills', 'Analytical skills', 'Business skills', 'Creative skills',
        'Medical skills', 'Leadership Skills', 'Communication Skills',
        'Marketing Skills', 'Training Skills'
    ]

    return render(request, "add_career_recommender.html", {"categories": categories})


def cr_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if user exists in the database
        user = CareerRecommender.objects.filter(username=username, password=password).first()
        
        if user:
            request.session['username'] = username
            return redirect("cr_dashboard")  # Redirect to dashboard if login is successful
        else:
            messages.error(request, "Invalid username or password")  # Show error message

    return render(request, "cr_login.html") 
from .models import Feedback
def feedback(request):
    if request.method == 'POST':
        # Extract data from POST request
        name = request.POST.get('name')
        feedback = request.POST.get('feedback')
        rate = request.POST.get('rate')

        # Create and save the Feedback object
        if name and feedback and rate:
            new_feedback = Feedback(name=name, feedback=feedback, rate=rate)
            new_feedback.save()

            # Return a success response (could be a redirect to a success page or feedback list)
            return JsonResponse({"message": "Feedback submitted successfully!"}, status=200)
        else:
            return JsonResponse({"message": "All fields are required!"}, status=400)

    return render(request, 'feedback.html')

def feedback_list(request):
    user = models.Feedback.objects.all()
    return render(request, 'feedback_list.html', {'user': user})

import random
from .models import exam, Question, Choice
def add_questions(request, exam_id):
    if request.method == 'POST':
        questions = request.POST.getlist('question_text')
        for i, question_text in enumerate(questions):
            new_question = Question(exam_id=exam_id, question_text=question_text)
            new_question.save()

            choices = request.POST.getlist(f'choice_text_{i}[]')
            correct_choices = request.POST.getlist(f'is_correct_{i}[]')

            for j, choice_text in enumerate(choices):
                is_correct = str(j) in correct_choices
                new_choice = Choice(question_id=new_question.id, choice_text=choice_text, is_correct=is_correct)
                new_choice.save()

        alert = "<script>alert('Exam creation successfull');window.location.href='/cr_dashboard/';</script>"
        return HttpResponse(alert)

    return render(request, 'add_questions.html', {'exam_id': exam_id})


def take_exam(request, exam_id):
    is_logged_in = "email" in request.session
    has_paid_subscription = False
    user = None  # Ensure user is always defined
    exam_instance = get_object_or_404(exam, id=exam_id)
    questions = Question.objects.filter(exam=exam_instance)

    if is_logged_in:
        email = request.session['email']
        user = models.register.objects.get(email=email)
        has_paid_subscription = Subscription.objects.filter(user=user, status="Active").exists()

    if request.method == 'POST':
        if not is_logged_in or user is None:  
            alert = "<script>alert('Please login to take the exam');window.location.href='/login/';</script>"
            return HttpResponse(alert)

        total_questions = questions.count()
        correct_answers = 0

        for question in questions:
            selected_choice_id = request.POST.get(f'question_{question.id}')
            if selected_choice_id:
                selected_choice = Choice.objects.get(id=selected_choice_id)
                if selected_choice.is_correct:
                    correct_answers += 1

        score = (correct_answers / total_questions) * 100

        if score >= 95:
            result = "Pass"
            job_recommendations = models.Job.objects.filter(jobdescription__icontains=exam_instance.category)
        else:
            result = "Fail"
            job_recommendations = []

        # Save the exam result for the user
        user_exam_result = UserExamResult.objects.create(
            user=user,
            exam=exam_instance,
            score=score
        )

        # Update the user's skill progress
        update_user_skill_progress(user, exam_instance.category)

        return render(request, 'exam_result.html', {
            'exam': exam_instance,
            'score': score,
            'result': result,
            'job_recommendations': job_recommendations,
            'is_logged_in': is_logged_in,
            'has_paid_subscription': has_paid_subscription
        })

    return render(request, 'take_exam.html', {'exam': exam_instance, 'questions': questions})




def crlist(request):
    cr = models.CareerRecommender.objects.all()
    return render(request, 'crlist.html', {'cr': cr})

def delete_cr(request, cr_id):
    cr_instance = get_object_or_404(CareerRecommender, id=cr_id)
    cr_instance.delete()
    messages.success(request, "Career Recommender deleted successfully.")
    return redirect('crlist')

def usersprofile(request):
    user = models.register.objects.all()
    return render(request, 'usersprofile.html', {'user': user})

def subscription_page(request):
    try:
        email = request.session.get('email')  # Get email from session
        user = get_object_or_404(register, email=email)
        
        # Fetch user's subscription details
        subscription = Subscription.objects.filter(user=user).last()  # Get the most recent subscription

        if subscription and subscription.status == "Active":
            subscription_status = "Active"
            subscription_amount = subscription.amount
            razorpay_order_id = subscription.razorpay_order_id
        else:
            subscription_status = "Inactive"
            subscription_amount = 500  # Amount in INR (₹500)
            razorpay_order_id = None  # No order if not paid yet

        return render(request, 'subscription_page.html', {
            'subscription_status': subscription_status,
            'subscription_amount': subscription_amount,
            'razorpay_order_id': razorpay_order_id,
            'user': user,
            'razorpay_key_id': settings.RAZORPAY_KEY_ID  # Pass Razorpay key to the template
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

import razorpay
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from .models import Subscription, Job
import json
from django.http import JsonResponse


def create_subscription(request):
    try:
        email = request.session.get('email')  # Get email from session
        if not email:
            return JsonResponse({"error": "User not authenticated"}, status=401)

        user = get_object_or_404(register, email=email)
        amount = 50000  # ₹500 in paise

        # Create Razorpay client
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

        # Create Order
        order_data = {"amount": amount, "currency": "INR", "payment_capture": "1"}
        order = client.order.create(order_data)

        # Save Subscription in Database
        subscription = Subscription.objects.create(
            user=user,
            razorpay_order_id=order["id"],
            amount=amount / 100,
            status="Pending"
        )

        return JsonResponse({"order_id": order["id"], "amount": amount, "key_id": settings.RAZORPAY_KEY_ID})

    except razorpay.errors.BadRequestError as e:
        return JsonResponse({"error": "Razorpay Error: " + str(e)}, status=400)

    except Exception as e:
        return JsonResponse({"error": "Server Error: " + str(e)}, status=500)



def verify_payment(request):
    if request.method == "POST":
        try:
            # Parse JSON request body
            data = json.loads(request.body)

            razorpay_order_id = data.get("razorpay_order_id")
            razorpay_payment_id = data.get("razorpay_payment_id")
            razorpay_signature = data.get("razorpay_signature")

            if not all([razorpay_order_id, razorpay_payment_id, razorpay_signature]):
                return JsonResponse({"error": "Missing payment details"}, status=400)

            # Get Subscription record
            subscription = get_object_or_404(Subscription, razorpay_order_id=razorpay_order_id)

            # Initialize Razorpay Client
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            params_dict = {
                "razorpay_order_id": razorpay_order_id,
                "razorpay_payment_id": razorpay_payment_id,
                "razorpay_signature": razorpay_signature
            }

            # Verify Payment Signature
            client.utility.verify_payment_signature(params_dict)

            # Update Subscription Status
            subscription.razorpay_payment_id = razorpay_payment_id
            subscription.razorpay_signature = razorpay_signature
            subscription.status = "Active"
            subscription.save()

            return JsonResponse({"message": "Payment successful!"})

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON format"}, status=400)

        except razorpay.errors.SignatureVerificationError:
            subscription.status = "Failed"
            subscription.save()
            return JsonResponse({"error": "Signature verification failed"}, status=400)

        except Exception as e:
            return JsonResponse({"error": f"Server error: {str(e)}"}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)


from .models import AppliedJob
def apply_for_job(request, job_id):
    email=request.session['email']
    user=models.register.objects.get(email=email)
    job = get_object_or_404(Job, id=job_id)


    subscription = Subscription.objects.filter(user=user, status="Active").exists()

    if not subscription:
        alert = "<script>alert('Need to get subscription to access');window.location.href='/home/';</script>"
        return HttpResponse(alert)
          

    # Check if the user has already applied for the job
    if AppliedJob.objects.filter(user=user, job=job).exists():
        alert = "<script>alert('Already applied for this job..');window.location.href='/home/';</script>"
        return HttpResponse(alert)

    # Save application in AppliedJob model
    AppliedJob.objects.create(user=user, job=job)
    alert = "<script>alert('Successfully submitted application');window.location.href='/home/';</script>"
    return HttpResponse(alert)

def myapplied_jobs(request):
    email=request.session['email']
    user=models.register.objects.get(email=email)
    jobs=AppliedJob.objects.filter(user=user)
    return render(request,'myapplied_jobs.html',{'jobs':jobs})

def view_applications(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    applied_jobs = AppliedJob.objects.filter(job=job)

    if request.method == "POST":
        # Handle status update
        application_id = request.POST.get("application_id")
        status = request.POST.get("status")
        application = get_object_or_404(AppliedJob, id=application_id)
        application.status = status
        application.save()

        return redirect('view_applications', job_id=job.id)

    return render(request, 'view_applications.html', {
        'job': job,
        'applied_jobs': applied_jobs
    })

from .models import UserExamResult,UserSkillProgress
def update_user_skill_progress(user, skill_name):
    # Get all the exams related to the skill category
    exams = exam.objects.filter(category=skill_name)
    total_score = 0
    total_exams = 0

    # Calculate the total score from all completed exams for that skill
    for exam_instance in exams:
        result = UserExamResult.objects.filter(user=user, exam=exam_instance).first()
        if result:
            total_score += result.score
            total_exams += 1

    # Calculate the average score (progress percentage)
    if total_exams > 0:
        progress_percentage = total_score / total_exams
    else:
        progress_percentage = 0  # Default to 0 if no exams were taken for this skill

    # Update the user's skill progress in the UserSkillProgress model
    user_skill_progress, created = UserSkillProgress.objects.get_or_create(user=user, skill_name=skill_name)
    user_skill_progress.progress_percentage = progress_percentage
    user_skill_progress.save()
  


def view_skill_progress(request):
    email = request.session['email']
    user = models.register.objects.get(email=email)

    # Get all exam results for the user
    exam_results = UserExamResult.objects.filter(user=user)

    # Prepare an empty list to store job recommendations for each exam
    exam_with_jobs = []

    for result in exam_results:
        # Get the related exam
        exam_instance = result.exam

        # Get job recommendations based on the exam category
        job_recommendations = Job.objects.filter(jobdescription__icontains=exam_instance.category)

        exam_with_jobs.append({
            'exam': exam_instance,
            'result': result,
            'job_recommendations': job_recommendations
        })

    # Get the skill progress for the user
    skill_progress = UserSkillProgress.objects.filter(user=user)

    # Get the jobs that the user has already applied for
    applied_jobs = AppliedJob.objects.filter(user=user).values_list('job_id', flat=True)

    return render(request, 'view_skill_progress.html', {
        'exam_with_jobs': exam_with_jobs,
        'skill_progress': skill_progress,
        'applied_jobs': applied_jobs  # Pass applied job IDs to the template
    })

def track_userprogress(request):
    username=request.session['username']
    if username:
        skill_progress = UserSkillProgress.objects.all()

        return render(request, 'track_userprogress.html', {
            'skill_progress': skill_progress
        })
    else:
        return redirect('cr_dashboard')

from .models import Notification
def create_notification(request):
    username = request.session.get('username')
    user = CareerRecommender.objects.get(username=username)

    # Fetch all notifications created by the current user
    notifications = Notification.objects.filter(user=user).order_by('-date_created')

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        notification_type = request.POST.get('notification_type')

        # Create a new notification
        Notification.objects.create(
            user=user,
            title=title,
            content=content,
            notification_type=notification_type
        )

        messages.success(request, "Notification posted successfully.")

        # Refresh the page with updated notifications
        return redirect('create_notification')  # Redirect to the same page to reload notifications

    return render(request, 'create_notification.html', {
        'notifications': notifications  # Pass notifications to the template
    })

def delete_notification(request, notification_id):
    # Fetch the notification object
    notification = get_object_or_404(Notification, id=notification_id)

    # Ensure the logged-in user is the one who created the notification
    if notification.user.username == request.session.get('username'):
        notification.delete()
        messages.success(request, "Notification deleted successfully.")
    else:
        messages.error(request, "You do not have permission to delete this notification.")
    return redirect('create_notification')
    
def user_notifications(request):
    notifications = Notification.objects.all().order_by('-date_created')
    return render(request, 'user_notifications.html', {
        'notifications': notifications
    })

from django.db.models import Q
from .models import Job, AppliedJob, UserExamResult, UserSkillProgress, CareerRecommender, register
from django.db.models import Count, Avg

def admin_reports(request):
    # Filters based on user input from request
    filters = Q()

    # Check if there's a filter for 'jobtitle'
    jobtitle_filter = request.GET.get('jobtitle')
    if jobtitle_filter:
        filters &= Q(jobtitle__icontains=jobtitle_filter)

    # Check if there's a filter for 'company'
    company_filter = request.GET.get('company')
    if company_filter:
        filters &= Q(company__icontains=company_filter)

    # Total number of users
    total_users = register.objects.count()

    # Total number of active career recommenders
    active_recommenders = CareerRecommender.objects.count()

    # Number of users who have taken exams
    users_with_exams = UserExamResult.objects.values('user').distinct().count()

    # Average skill progress across all users
    avg_skill_progress = UserSkillProgress.objects.aggregate(Avg('progress_percentage'))['progress_percentage__avg']

    # Number of job applications made by users
    total_job_applications = AppliedJob.objects.count()

    # Number of users who are placed (Accepted job applications)
    users_placed = AppliedJob.objects.filter(status="Accepted").values('user').distinct().count()

    # Job details (for example, job count and details)
    total_jobs = Job.objects.count()

    # Job statistics (optional: filter by jobtitle or company)
    job_statistics = Job.objects.filter(filters).annotate(num_applications=Count('appliedjob')).values('jobtitle', 'num_applications')

    context = {
        'total_users': total_users,
        'active_recommenders': active_recommenders,
        'users_with_exams': users_with_exams,
        'avg_skill_progress': avg_skill_progress,
        'total_job_applications': total_job_applications,
        'users_placed': users_placed,
        'total_jobs': total_jobs,
        'job_statistics': job_statistics
    }

    return render(request, 'admin_reports.html', context)

def subscribedusers(request):
    users=models.Subscription.objects.all()
    return render(request,'subscribedusers.html',{'users':users})

def del_tranhistory(request,id):
    # Fetch the notification object
    obj = get_object_or_404(Subscription, id=id)
    obj.delete()
    messages.success(request, "Notification deleted successfully.")
    return redirect('subscribedusers')