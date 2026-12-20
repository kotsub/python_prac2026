class Sender:
    first = True

    @classmethod
    def report(cls):
        if Sender.first:
            print("Greetings!")
            Sender.first = False
        else:
            print("Get away!")


class Asker:
    @staticmethod
    def askall(lst):
        for obj in lst:
            obj.report()


asker = Asker()
senders = [Sender(), Sender(), Sender()]

asker.askall(senders)
