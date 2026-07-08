marks={
	"math":90,
	"science":85,
	"history":98
	}
def avg_grade(grades):
	total=sum(grades.values())
	avg=total/len(grades)
	return avg

print("average marks is ",avg_grade(marks))
