class Condition:
    def __init__(self, name, causes=None, high_risk_causes=None, symptoms=None, exams_tests_par=None,
                 exams_tests_list=None, treatment_par=None, treatment_list=None, outlook_par=None, outlook_list=None,
                 possible_complications=None, possible_complications_list=None, professional_help=None,
                 prevention=None, prevention_list=None, alt_names=None):
        self.name = name
        self.causes = causes if causes is not None else []
        self.high_risk_causes = high_risk_causes if high_risk_causes is not None else []
        self.symptoms = symptoms if symptoms is not None else []
        self.exams_tests_par = exams_tests_par if exams_tests_par is not None else []
        self.exams_tests_list = exams_tests_list if exams_tests_list is not None else []
        self.treatment_par = treatment_par if treatment_par is not None else []
        self.treatment_list = treatment_list if treatment_list is not None else []
        self.outlook_par = outlook_par if outlook_par is not None else []
        self.outlook_list = outlook_list if outlook_list is not None else []
        self.possible_complications = possible_complications if possible_complications is not None else []
        self.possible_complications_list = possible_complications_list if possible_complications_list is not None else []
        self.professional_help = professional_help if professional_help is not None else []
        self.prevention = prevention if prevention is not None else []
        self.prevention_list = prevention_list if prevention_list is not None else []
        self.alt_names = alt_names if alt_names is not None else []

    def __repr__(self):
        return f"Condition({', '.join(f'{key}={value}' for key, value in self.__dict__.items())})"

