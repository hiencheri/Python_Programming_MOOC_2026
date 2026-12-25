# TEE RATKAISUSI TÄHÄN:
class Money:
    def __init__(self, _euros: int, _cents: int):
        self._euros = _euros
        self._cents = _cents

    def __str__(self):
        if self._cents>=10:
            return f"{self._euros}.{self._cents} eur"
        else:
            return f"{self._euros}.0{self._cents} eur"
    def __eq__(self, another):
        return self._euros ==another._euros and self._cents==another._cents
    def __ne__(self,another):
        return self._euros!=another._euros or self._cents!=another._cents
    def __lt__(self, another):
        if  self._euros< another._euros:
            return True
        elif self._euros ==another._euros:
            if self._cents<another._cents:
                return True
            else:
                return False
        else:
            return False
    def __gt__(self,another):
        if self._euros>another._euros:
            return True
        elif self._euros == another._euros:
            if self._cents > another._cents:
                return True
            else:
                return False
        else:
            return False
    def __add__(self, another):
        result = Money(0,0)
        result._cents = self._cents + another._cents
        result._euros = self._euros + another._euros
        if result._cents>=100:
            result._cents-=100
            result._euros+=1
        return result
    def __sub__(self, another):
        result=Money(0,0)
        if Money.__lt__(self, another):
            raise ValueError ("a negative result is not allowed")
        else:
            if self._cents>=another._cents:
                result._cents = self._cents - another._cents
                result._euros = self._euros - another._euros
            else:
                result._cents = self._cents +100 - another._cents
                result._euros = self._euros - another._euros-1
        return result         
       
if __name__ =="__main__":
    e1 = Money(4, 5)
    print(e1)
    e1.euros = 1000
    print(e1)
