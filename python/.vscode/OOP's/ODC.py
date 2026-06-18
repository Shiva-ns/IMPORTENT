# Define a class for the Company
class Company:
    def __init__(self, name, manager):
        self.name = name
        self.manager = manager

# Define a class for Validation Teams
class ValidationTeam:
    def __init__(self, lead_name, validation_type, systems):
        self.lead_name = lead_name    # Attribute: Team lead
        self.validation_type = validation_type  # Attribute: Type of validation
        self.systems = systems        # Attribute: Systems used

    def display_work(self):  # Method to describe the team's work
        print(f"{self.lead_name} handles {self.validation_type} validation.")
        print(f"They use the systems: {', '.join(self.systems)}.")

# Main Program
# Create a company object
company = Company("Smart SOC", "Lakshmi")

# Create team objects
pi_bios_team = ValidationTeam("Adarsh", "PI BIOS", ["Volcano", "Ruby", "Quartz"])
patch_bios_team = ValidationTeam("Santhosh", "Patch BIOS", ["Galena", "Chalupa"])
bmc_team = ValidationTeam("Shivaraj", "BMC Firmware", ["Purico", "Ruby"])
weekly_bios_team = ValidationTeam("Sakshi", "Weekly BIOS", ["Volcano", "Galena"])

# Display information
print(f"Company: {company.name}")
print(f"Manager: {company.manager}\n")

# Use objects and methods
print("Team Details:\n")
pi_bios_team.display_work()
patch_bios_team.display_work()
bmc_team.display_work()
weekly_bios_team.display_work()

'''Output:
yaml
Copy code
Company: Smart SOC
Manager: Lakshmi

Team Details:

Adarsh handles PI BIOS validation.
They use the systems: Volcano, Ruby, Quartz.

Santhosh handles Patch BIOS validation.
They use the systems: Galena, Chalupa.

Shivaraj handles BMC Firmware validation.
They use the systems: Purico, Ruby.

Sakshi handles Weekly BIOS validation.
They use the systems: Volcano, Galena.'''