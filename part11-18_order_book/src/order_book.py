# Write your solution here:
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
                return
            else:
                continue
        raise ValueError("There is no task with the given id")
        
        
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
            raise ValueError("there is no task with the given programmer")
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
            




if __name__ =="__main__":
    orders = OrderBook()
    orders.add_order("program webstore", "Adele", 10)
    orders.add_order("program mobile app for workload accounting", "Adele", 25)
    orders.add_order("program app for practising mathematics", "Adele", 100)
    orders.add_order("program the next facebook", "Eric", 1000)

    orders.mark_finished(1)
    orders.mark_finished(2)

    status = orders.status_of_programmer("Adele")
    print(status)
# (2, 1, 35, 100)