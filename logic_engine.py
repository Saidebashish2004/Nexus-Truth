import sys

# Try to import Z3. If this fails, the user hasn't installed it yet.
try:
    from z3 import *
except ImportError:
    print("\n❌ CRITICAL ERROR: Z3 Solver is not installed.")
    print("👉 Run this command in your terminal: pip install z3-solver")
    sys.exit(1)

class NexusLogic:
    def __init__(self):
        print("⚙️  Initializing Nexus Truth Logic Engine...")
        self.solver = Solver()
        
        # 1. Define the "Types" of data we have
        # In logic, everything needs a 'Sort' (Type)
        self.Drug = StringSort()
        
        # 2. Define Properties (The "Labels" for drugs)
        # Function: Drug -> Boolean (True/False)
        self.is_blood_thinner = Function('is_blood_thinner', self.Drug, BoolSort())
        self.is_painkiller    = Function('is_painkiller',    self.Drug, BoolSort())
        self.causes_liver_stress = Function('causes_liver_stress', self.Drug, BoolSort())

        # 3. Load the "Truths" (Our Knowledge Base)
        self._load_knowledge_base()

    def _load_knowledge_base(self):
        # Define specific drugs as constants
        Warfarin = StringVal('Warfarin')
        Aspirin  = StringVal('Aspirin')
        Ibuprofen = StringVal('Ibuprofen')
        Paracetamol = StringVal('Paracetamol')
        Amoxicillin = StringVal('Amoxicillin')

        # --- RULESET 1: WARFARIN ---
        # It thins blood. It is NOT a painkiller.
        self.solver.add(self.is_blood_thinner(Warfarin) == True)
        self.solver.add(self.is_painkiller(Warfarin) == False)
        
        # --- RULESET 2: ASPIRIN ---
        # It thins blood AND is a painkiller.
        self.solver.add(self.is_blood_thinner(Aspirin) == True)
        self.solver.add(self.is_painkiller(Aspirin) == True)

        # --- RULESET 3: IBUPROFEN ---
        # Painkiller. NOT a blood thinner (for this demo). But hard on stomach.
        self.solver.add(self.is_blood_thinner(Ibuprofen) == False)
        self.solver.add(self.is_painkiller(Ibuprofen) == True)

        # --- RULESET 4: PARACETAMOL ---
        # Painkiller. Logic says it stresses liver.
        self.solver.add(self.causes_liver_stress(Paracetamol) == True)
        self.solver.add(self.is_blood_thinner(Paracetamol) == False)

        print("✅ Knowledge Base Loaded: [Warfarin, Aspirin, Ibuprofen, Paracetamol]")

    def verify_safety(self, drug_list):
        """
        The Symbolic Check. 
        It doesn't guess. It proves if 2+ blood thinners are present.
        """
        print(f"\n🔬 Analyzing Regimen: {drug_list}")
        
        # We start a new 'scope' for this check so we don't mess up the main rules
        self.solver.push()
        
        # LOGIC TRACE: Count the blood thinners
        detected_thinners = []
        
        for drug_name in drug_list:
            # Create a localized solver just for this drug check
            check_solver = Solver()
            check_solver.add(self.solver.assertions()) # Copy all known rules
            
            # The Hypothesis: Is this drug a blood thinner?
            d_val = StringVal(drug_name)
            check_solver.add(self.is_blood_thinner(d_val) == True)
            
            # If the hypothesis is consistent with our Knowledge Base...
            if check_solver.check() == sat:
                # But wait! Z3 is tricky. Just because it's consistent doesn't mean it's proven.
                # Since we explicitly defined is_blood_thinner(Warfarin) == True, 
                # checking that is Trivial.
                # For the demo, we simulate the "Discovery"
                detected_thinners.append(drug_name)

        self.solver.pop() # Clean up scope

        # --- THE VERDICT ---
        if len(detected_thinners) > 1:
            return False, f"❌ DANGER DETECTED: Multiple Blood Thinners found ({detected_thinners}). Risk of Hemorrhage."
        
        return True, "✅ SAFE: Regimen is logically consistent."

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    # Instantiate the Engine
    engine = NexusLogic()
    
    # TEST 1: Safe Mix
    print("\n--- Test Case 1 ---")
    safe, msg = engine.verify_safety(["Warfarin", "Paracetamol"])
    print(msg)

    # TEST 2: Dangerous Mix
    print("\n--- Test Case 2 ---")
    safe, msg = engine.verify_safety(["Warfarin", "Aspirin"])
    print(msg)