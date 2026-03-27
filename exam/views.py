from django.shortcuts import render, redirect
from .models import Institution,Question, StudentRegistration, Result
def home(request):
    return render(request,'home.html')
def institution_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        inst = Institution.objects.filter(username=username, password=password).first()

        if inst:
            request.session['institution'] = inst.id
            return redirect('dashboard')

        else:
            return render(request,'institution_login.html',
                          {'error':'Invalid Username or Password'})

    return render(request,'institution_login.html')
            

def dashboard(request):

    if 'institution' not in request.session:
        return redirect('/')

    return render(request,'dashboard.html')


    

def student_registration(request):

    if request.method == "POST":

        StudentRegistration.objects.create(

            region=request.POST['region'],
            centre=request.POST['centre'],
            exam=request.POST['exam'],
            name=request.POST['name'],
            location=request.POST['location'],
            city=request.POST['city'],
            mobile=request.POST['mobile'],
            email=request.POST['email'],
            state=request.POST['state']

        )

        return redirect('exam_page',qno=1)

    return render(request,'student_registration.html')
questions = [

{"question":"Who is the Prime Minister of India?",
"options":["Narendra Modi","Rahul Gandhi","Amit Shah","Arvind Kejriwal"],
"answer":"Narendra Modi"},

{"question":"Which planet is called the Red Planet?",
"options":["Earth","Mars","Jupiter","Saturn"],
"answer":"Mars"},

{"question":"Who invented the Computer?",
"options":["Charles Babbage","Bill Gates","Steve Jobs","Alan Turing"],
"answer":"Charles Babbage"},

{"question":"Capital of Tamil Nadu?",
"options":["Chennai","Madurai","Salem","Trichy"],
"answer":"Chennai"},

{"question":"Largest ocean in the world?",
"options":["Indian","Pacific","Atlantic","Arctic"],
"answer":"Pacific"},
{"question":"National animal of India?",
"options":["Lion","Elephant","Tiger","Leopard"],
"answer":"Tiger"},

{"question":"Which gas do plants use?",
"options":["Oxygen","Carbon Dioxide","Nitrogen","Hydrogen"],
"answer":"Carbon Dioxide"},

{"question":"First President of India?",
"options":["Rajendra Prasad","Nehru","Gandhi","Patel"],
"answer":"Rajendra Prasad"},

{"question":"Fastest land animal?",
"options":["Tiger","Cheetah","Lion","Horse"],
"answer":"Cheetah"},

{"question":"Which country built the Taj Mahal?",
"options":["India","Pakistan","Afghanistan","Iran"],
"answer":"India"},

{"question":"How many continents are there?",
"options":["5","6","7","8"],
"answer":"7"},
{"question":"Which is the largest planet?",
"options":["Earth","Mars","Jupiter","Venus"],
"answer":"Jupiter"},

{"question":"Who discovered gravity?",
"options":["Newton","Einstein","Tesla","Edison"],
"answer":"Newton"},

{"question":"Which is the national bird of India?",
"options":["Peacock","Eagle","Parrot","Crow"],
"answer":"Peacock"},

{"question":"Currency of India?",
"options":["Dollar","Rupee","Yen","Euro"],
"answer":"Rupee"},
{"question":"Which is the tallest mountain?",
"options":["Everest","K2","Kangchenjunga","Makalu"],
"answer":"Everest"},

{"question":"Which planet is closest to the Sun?",
"options":["Mercury","Venus","Earth","Mars"],
"answer":"Mercury"},

{"question":"Who invented the telephone?",
"options":["Alexander Graham Bell","Newton","Tesla","Edison"],
"answer":"Alexander Graham Bell"},
{"question":"Which is the tallest mountain?",
"options":["Everest","K2","Kangchenjunga","Makalu"],
"answer":"Everest"},

{"question":"Which planet is closest to the Sun?",
"options":["Mercury","Venus","Earth","Mars"],
"answer":"Mercury"},

]
    


def exam_page(request, qno):

    total = len(questions)

    if request.method == "POST":

        selected = request.POST.get("answer")

        correct = questions[qno-1]["answer"]

        score = request.session.get("score",0)

        if selected == correct:
            score += 1

        request.session["score"] = score

        if qno < total:
            return redirect('exam_page', qno=qno+1)

        else:
            return redirect('result_page')

    context = {
        "question": questions[qno-1],
        "qno": qno,
        "total": total,
        "question_numbers": range(1,total+1)
    }

    return render(request,"exam.html",context)

def result_page(request):

    score = request.session.get("score", )
    total = len(questions)

    return render(request, "result.html", {
        "score": score,
        "total": total
    })