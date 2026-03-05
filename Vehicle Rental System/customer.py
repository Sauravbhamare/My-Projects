class Customer:
    def __init__(self, cid, name, phone, email, password):
        self.cid = cid
        self.name = name
        self.phone = phone
        self.email = email
        self.password = password

    def __str__(self):
        return f"CUSTOMER_ID:{self.cid},NAME:{self.name},PHONE:{self.phone},EMAIL:{self.email},PASSWORD:{self.password}"
