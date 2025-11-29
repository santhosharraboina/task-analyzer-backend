from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import TaskSerializer
from .scoring import calculate_priority
from datetime import datetime
from django.core.exceptions import ValidationError

@api_view(['POST'])
def analyze_tasks(request):
    
    if not isinstance(request.data, list):
        return Response({"non_field_errors":["Expected a list of tasks"]}, status=status.HTTP_400_BAD_REQUEST)

    ser = TaskSerializer(data=request.data, many=True)
    ser.is_valid(raise_exception=True)
    tasks = ser.validated_data


    results = []
    for t in tasks:
        
        score = calculate_priority(t)
        
        if score >= 60:
            priority = "High"
        elif score >= 30:
            priority = "Medium"
        else:
            priority = "Low"
        explanation = f"Importance:{t['importance']} Urgency points from date; Effort bonus applied; Dependencies:{len(t.get('dependencies', []))}"
        out = {**t, "score": score, "priority": priority, "explanation": explanation}
        results.append(out)

    results_sorted = sorted(results, key=lambda x: x["score"], reverse=True)
    return Response(results_sorted)

@api_view(['GET'])
def suggest_tasks(request):
   
    return Response({"message":"Use POST /api/tasks/analyze/ with a tasks list; take top 3 from response client-side."})
