from django.shortcuts import render

def math_form(request):
    """Muestra el formulario para ingresar x, y, z"""
    return render(request, 'math_operations/math_form.html')

def calculate(request):
    """Procesa los valores y realiza las operaciones"""
    if request.method == 'POST':
        # Obtener valores originales
        original_x = float(request.POST.get('x'))
        original_y = float(request.POST.get('y'))
        original_z = float(request.POST.get('z'))
        
        # Guardar valores originales
        x = original_x
        y = original_y
        z = original_z
        
        # Paso 1: Valor inicial
        step1 = x
        
        # Paso 2: x += y
        x += y
        step2 = x
        
        # Paso 3: x -= z
        x -= z
        step3 = x
        
        # Paso 4: x *= y
        x *= y
        step4 = x
        
        # Paso 5: x %= z
        if z != 0:
            x %= z
            step5 = x
        else:
            step5 = "Error: Cannot perform modulo by zero"
        
        # Paso 6: x /= z
        if z != 0:
            x /= z
            step6 = x
        else:
            step6 = "Error: Cannot divide by zero"
        
        # Resultado final: x + y + z
        if isinstance(step6, (int, float)):
            final_result = x + y + z
        else:
            final_result = "Error in calculation"
        
        # Preparar contexto para el template
        context = {
            'original_x': original_x,
            'original_y': original_y,
            'original_z': original_z,
            'step1': step1,
            'step2': step2,
            'step3': step3,
            'step4': step4,
            'step5': step5,
            'step6': step6,
            'final_result': final_result,
        }
        
        return render(request, 'math_operations/results.html', context)
    
    # Si no es POST, redirigir al formulario
    return render(request, 'math_operations/math_form.html')
