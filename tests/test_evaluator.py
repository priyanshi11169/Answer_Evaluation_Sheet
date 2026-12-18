from app.modules.answer_evaluator import AnswerEvaluator

evaluator = AnswerEvaluator()

result = evaluator.evaluate_answer(
    student_answer="Plants use sunlight to make food.",
    reference_answer="Photosynthesis is the process by which plants use sunlight to make food.",
    max_marks=5
)

print(result)