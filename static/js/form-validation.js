(function () {
  function markRequired(form) {
    form.querySelectorAll('input[type="text"], input[type="number"], textarea').forEach(function (input) {
      if (!input.name) return;
      if (input.name.indexOf('entrada') === 0 || input.name.indexOf('Signo') === 0 ||
          input.name.indexOf('Exponente') === 0 || input.name.indexOf('Mantisa') === 0 ||
          input.name === 'nombreMatriz' || input.name === 'datosMatriz' ||
          input.name === 'entradaExpresionCalculo') {
        input.required = true;
        input.setAttribute('maxlength', input.getAttribute('maxlength') || '200');
      }
      if (input.name.indexOf('error-tolerado') !== -1) {
        input.setAttribute('inputmode', 'decimal');
        input.pattern = '^(0(\\.\\d+)?|1(\\.0+)?)$|^\\d*\\.?\\d+([eE][-+]?\\d+)?$';
      }
      if (input.name.indexOf('cantidad') !== -1 || input.name.indexOf('orden') !== -1) {
        input.setAttribute('inputmode', 'numeric');
        input.pattern = '^[1-9]\\d*$';
      }
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('form').forEach(function (form) {
      markRequired(form);
      form.addEventListener('submit', function (event) {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
          var firstInvalid = form.querySelector(':invalid');
          if (firstInvalid) {
            firstInvalid.focus();
          }
        }
        form.classList.add('was-validated');
      });
    });
  });
})();
