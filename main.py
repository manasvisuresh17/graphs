import matplotlib.pyplot as plt
students_names=["sanjay","rahul","karam","wasim","ajay","sartaj","priya"]
students_marks=[35,50,20,40,25,40,30]
marks_perc=[]
for x in students_marks:
    res=(x/50)*100
    marks_perc.append(res)
print(marks_perc)
def line_chart_of_student_and_marks():
    plt.plot(students_names,students_marks)
    plt.title("students marks graph")
    plt.xlable("students name")
    plt.ylable("students marks")
    plt.show()
line_chart_of_student_and_marks()
def percentage_bar_chart():
    plt.bar(students_names,marks_perc)
    plt.title("students' percentage graph")
    plt.xlabel("students name")
    plt.ylabel("students percentage")
    plt.show()
percentage_bar_chart()
