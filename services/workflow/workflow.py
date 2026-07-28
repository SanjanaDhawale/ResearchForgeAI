class WorkflowEngine:

    STAGES = [
        "Project Setup",
        "Research Planning",
        "Outline Generation",
        "Paper Draft",
        "Quality Review",
        "Export"
    ]

    @staticmethod
    def next_stage(current_stage):

        try:
            index = WorkflowEngine.STAGES.index(current_stage)

            if index < len(WorkflowEngine.STAGES) - 1:
                return WorkflowEngine.STAGES[index + 1]

        except ValueError:
            pass

        return current_stage

    @staticmethod
    def reset():
        return WorkflowEngine.STAGES[0]