class Package:
        
    def __init__(self,package_id,address,city,state,zip_code,deadline,weight,notes,status,delivery_time):
        self.package_id = package_id
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.deadline = deadline
        self.weight = weight
        self.notes = notes
        self.status = status
        self.delivery_time = delivery_time
        self.departure_time = None
    
    def format_time(self, td):
        if td is None:
            return "N/A"
        total_seconds = int(td.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        period = "AM" if hours < 12 else "PM"
        display_hour = hours % 12 or 12
        return f"{display_hour}:{minutes:02d} {period}"

    def update_status(self, convert_timedelta):
        if self.delivery_time < convert_timedelta:
            self.status = "Delivered"
        elif self.departure_time > convert_timedelta:
            self.status = "At Hub"
        else:
            self.status = "En Route"

    def __str__(self):
        return (f"Package {self.package_id} | {self.address}, {self.city}, {self.state} {self.zip_code} | "
                f"Deadline: {self.deadline} | Weight: {self.weight} | Status: {self.status} | "
                f"Departed: {self.format_time(self.departure_time)} | Delivered: {self.format_time(self.delivery_time)}")