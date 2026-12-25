# Write your solution here
# If you use the classes made in the previous exercise, copy them here
class Task:
    list_tasks=[]

    def __init__(self, description:str, programmer:str, workload: int, state: str ="NOT FINISHED"):
        self.description=description
        self.programmer=programmer
        self.workload=workload
        self.state="NOT FINISHED"
        Task.list_tasks.append(description)
        self.id=len(Task.list_tasks)
    def is_finished(self):
        return True if self.state== "FINISHED" else False
    def mark_finished(self):
        self.state= "FINISHED"
    def __str__(self):
        return f"{self.id}: {self.description} ({self.workload} hours), programmer {self.programmer} {self.state}"
class OrderBook:
    def __init__(self, ):
        self.all_programmers=[]
        self.orders=[]

    def add_order(self, description:str, programmer:str, workload:int):
        self.orders.append(Task(description, programmer, workload))
        self.all_programmers.append(programmer)
    def all_orders(self):
        return self.orders
    def programmers(self):
        result=list(set(self.all_programmers))
        return  result
    def mark_finished(self, id: int):
        for task in self.orders:
            if id==task.id:
                task.state="FINISHED"
                print("marked as finished")
                return
            else:
                continue
        print("erroneous input")
        
        
    def finished_orders(self):
        return [task for task in self.orders if task.state =="FINISHED"]
    def unfinished_orders(self):
        return [task for task in self.orders if task.state =="NOT FINISHED"]
    def status_of_programmer(self, programmer: str):
        number_finish=0
        number_unfinish=0
        workload_finish=0
        workload_unfinish=0
        if programmer not in self.programmers():
            return None
        else:
            for task in self.orders:
                if task.programmer!=programmer:
                    continue
                else:
                    if task.state=="FINISHED":
                        number_finish+=1
                        workload_finish+=task.workload
                    else:
                        number_unfinish+=1
                        workload_unfinish+=task.workload
        return (number_finish,number_unfinish,workload_finish,workload_unfinish)
class Application:
    def __init__(self):
        self.app = OrderBook()
    def help(self):
        print("commands:")
        print("0 exit")
        print("1 add order")
        print("2 list finished tasks")
        print("3 list unfinished tasks")
        print("4 mark task as finished")
        print("5 programmers")
        print("6 status of programmer")
    def add_order(self):
        description=input("description: ")
        programmer_workload =input("programmer and workload estimate: ")
        if " " not in programmer_workload:
            print("erroneous input")
        else:
            programmer=programmer_workload.split(" ")[0]
            try:
                workload=int(programmer_workload.split(" ")[1])
                self.app.add_order(description, programmer, workload)
                print("added!")
            except ValueError:
                print("erroneous input")

    def unfinished_tasks(self):
        if len(self.app.unfinished_orders())==0:
            print("all finished tasks")
        else:
            for task in self.app.unfinished_orders():
                print(task)
    def finishes_tasks(self):
        if len(self.app.finished_orders())==0:
            print("no finished tasks")
        else:
            for task in self.app.finished_orders():
                print(task)
    def mark_finish(self):
        try:
            id_task =int(input("id: "))
            self.app.mark_finished(id_task)
        except ValueError:
            print("erroneous input")
        
    def status(self):
        pro=input("programmer: ")
        result=self.app.status_of_programmer(pro)
        if result != None:
            print(f"tasks: finished {result[0]} not finished {result[1]}, hours: done {result[2]} scheduled {result[3]}")
        else:
            print("erroneous input")
    def app_programmers(self):
        for pro in self.app.programmers():
            print(pro)

    def execute(self):
        self.help()
        while True:
            command=int(input("command: "))
            if command==0:
                break
            elif command==1:
                self.add_order()
            elif command==2:
                self.finishes_tasks()
            elif command ==3:
                self.unfinished_tasks()
            elif command==4:
                self.mark_finish()
            elif command==5:
                self.app_programmers()
            elif command==6:
                self.status()
            else:
                self.help()
                


my_app=Application()
my_app.execute()
