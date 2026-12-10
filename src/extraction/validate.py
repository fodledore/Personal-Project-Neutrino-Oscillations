class ValidatePhysical:
    """
    Validate that the model has extracted parameters
    following the required criteria.
    """
    def __init__(self, ub_deg = 360, lb_deg = 0, lb_mass = 0, ext = None):
        if ext is None:
            print("No parameters given!")
        self.ub_deg = ub_deg #upper bound for answers given in degrees
        self.lb_deg = lb_deg #lower bound for answers given in degrees
        self.lb_mass = lb_mass 
        self.ext = ext #Pydantic BaseModel class containing the extracted parameters

        self.degrees = ["theta12_deg", "theta13_deg", "theta23_deg", "delta_cp_deg"]
        self.masses = ["delta_m21_sq_ev2", "delta_m13_sq_ev2", "delta_m23_sq_ev2"]

        #Errors
        self.errors_total = 0

    def check_all(self):
        self.check_bound_degrees()
        self.check_bound_masses()

    def check_bound_degrees(self):
        for deg in self.degrees:
            val = self.ext[deg]
            if val < self.lb_deg or val > self.ub_deg:
                print(deg + " is outside of bound")
                self.errors_total += 1

    def check_bound_masses(self):
        #TODO: different versions for inverted vs normal mass ordering
        for mass in self.masses:
            val = self.ext[mass]
            if val < self.lb_mass:
                print(mass + "negative")
                self.errors_total += 1
        