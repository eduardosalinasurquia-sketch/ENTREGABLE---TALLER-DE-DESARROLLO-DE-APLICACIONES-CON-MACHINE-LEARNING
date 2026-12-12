const MODEL_BASE = './modelo/';
let model = null;
let selectedImage = null;

const upload = document.querySelector('#imageUpload');
const preview = document.querySelector('#preview');
const predictButton = document.querySelector('#predictButton');
const status = document.querySelector('#status');
const result = document.querySelector('#result');
const loadingSpinner = document.querySelector('#loadingSpinner');
const expectedClass = document.querySelector('#expectedClass');
const saveResultButton = document.querySelector('#saveResultButton');
const classPickerButton = document.querySelector('#classPickerButton');
const classMenu = document.querySelector('#classMenu');
const saveRow = document.querySelector('.save-row');
let currentResult = null;
const savedResults = [];
const ambientOrb = document.querySelector('.ambient-orb');

// Movimiento continuo con rebote calculado según el tamaño real de la ventana.
if (ambientOrb) {
  const card = document.querySelector('.card');
  const initialSize = ambientOrb.getBoundingClientRect().width;
  const cardRect = card ? card.getBoundingClientRect() : null;
  let x = cardRect
    ? cardRect.left + Math.random() * cardRect.width - initialSize / 2
    : Math.random() * Math.max(1, window.innerWidth - initialSize);
  let y = cardRect
    ? cardRect.top + cardRect.height / 2 - initialSize / 2
    : Math.random() * Math.max(1, window.innerHeight - initialSize);
  let vx = (Math.random() > 0.5 ? 1 : -1) * (34 + Math.random() * 26);
  let vy = (Math.random() > 0.5 ? 1 : -1) * (24 + Math.random() * 22);
  let previousTime = performance.now();
  let dragging = false;
  let dragOffsetX = 0;
  let dragOffsetY = 0;

  function viewportSize() {
    const viewport = window.visualViewport;
    return {
      width: viewport ? viewport.width : document.documentElement.clientWidth,
      height: viewport ? viewport.height : document.documentElement.clientHeight
    };
  }

  function animateOrb(now) {
    const delta = Math.min((now - previousTime) / 1000, 0.05);
    previousTime = now;
    const size = ambientOrb.getBoundingClientRect().width;
    const viewport = viewportSize();
    const minX = -size / 2;
    const minY = -size / 2;
    const maxX = viewport.width - size / 2;
    const maxY = viewport.height - size / 2;

    if (!dragging) {
      x += vx * delta;
      y += vy * delta;
    }
    if (x <= minX || x >= maxX) { x = Math.max(minX, Math.min(x, maxX)); vx *= -1; }
    if (y <= minY || y >= maxY) { y = Math.max(minY, Math.min(y, maxY)); vy *= -1; }

    ambientOrb.style.left = `${x}px`;
    ambientOrb.style.top = `${y}px`;
    requestAnimationFrame(animateOrb);
  }

  ambientOrb.addEventListener('pointerdown', (event) => {
    const rect = ambientOrb.getBoundingClientRect();
    dragging = true;
    ambientOrb.setPointerCapture(event.pointerId);
    dragOffsetX = event.clientX - rect.left;
    dragOffsetY = event.clientY - rect.top;
    ambientOrb.style.cursor = 'grabbing';
  });

  ambientOrb.addEventListener('pointermove', (event) => {
    if (!dragging) return;
    const size = ambientOrb.getBoundingClientRect().width;
    const viewport = viewportSize();
    x = Math.max(-size / 2, Math.min(event.clientX - dragOffsetX, viewport.width - size / 2));
    y = Math.max(-size / 2, Math.min(event.clientY - dragOffsetY, viewport.height - size / 2));
  });

  function releaseOrb(event) {
    if (!dragging) return;
    dragging = false;
    vx = (Math.random() > 0.5 ? 1 : -1) * (34 + Math.random() * 26);
    vy = (Math.random() > 0.5 ? 1 : -1) * (24 + Math.random() * 22);
    if (event.pointerId !== undefined && ambientOrb.hasPointerCapture(event.pointerId)) {
      ambientOrb.releasePointerCapture(event.pointerId);
    }
    ambientOrb.style.cursor = 'grab';
  }

  ambientOrb.addEventListener('pointerup', releaseOrb);
  ambientOrb.addEventListener('pointercancel', releaseOrb);

  window.addEventListener('resize', () => {
    const size = ambientOrb.getBoundingClientRect().width;
    const viewport = viewportSize();
    x = Math.min(x, viewport.width - size / 2);
    y = Math.min(y, viewport.height - size / 2);
  });
  if (window.visualViewport) window.visualViewport.addEventListener('resize', () => window.dispatchEvent(new Event('resize')));
  requestAnimationFrame(animateOrb);
}

async function loadModel() {
  try {
    model = await tmImage.load(`${MODEL_BASE}model.json`, `${MODEL_BASE}metadata.json`);
    status.textContent = 'Modelo cargado. Selecciona una imagen.';
  } catch (error) {
    status.textContent = 'No se pudo cargar el modelo. Verifica la carpeta web/modelo/. Ejecuta con localhost.';
    console.error(error);
  }
}

upload.addEventListener('change', (event) => {
  const file = event.target.files[0];
  if (!file) return;
  selectedImage = new Image();
  selectedImage.onload = () => {
    preview.src = selectedImage.src;
    preview.hidden = false;
    predictButton.disabled = true;
    expectedClass.disabled = false;
    classPickerButton.disabled = false;
    saveResultButton.disabled = savedResults.length === 0;
    status.textContent = model ? 'Imagen lista para clasificar.' : 'Esperando el modelo.';
  };
  selectedImage.src = URL.createObjectURL(file);
});

classPickerButton.addEventListener('click', () => {
  if (!classPickerButton.disabled) {
    classMenu.hidden = !classMenu.hidden;
    saveRow?.classList.toggle('menu-open', !classMenu.hidden);
  }
});
classMenu.querySelectorAll('button').forEach((option) => {
  option.addEventListener('click', () => {
    expectedClass.value = option.dataset.value;
    classPickerButton.textContent = option.textContent;
    predictButton.disabled = !model || !selectedImage || !expectedClass.value;
    classMenu.hidden = true;
    saveRow?.classList.remove('menu-open');
  });
});
document.addEventListener('click', (event) => {
  if (!event.target.closest('#classPicker')) {
    classMenu.hidden = true;
    saveRow?.classList.remove('menu-open');
  }
});

predictButton.addEventListener('click', async () => {
  if (!model || !selectedImage) return;
  predictButton.disabled = true;
  loadingSpinner.hidden = false;
  status.textContent = 'Clasificando imagen...';
  result.textContent = '';
  try {
    await selectedImage.decode();
    const predictions = await model.predict(preview, false);
    predictions.sort((a, b) => b.probability - a.probability);
    const best = predictions[0];
    const confidence = best.probability * 100;
    const uncertain = confidence < 70;
    result.className = uncertain ? 'uncertain' : 'confident';
    result.textContent = uncertain
      ? `Resultado incierto (${best.className}, ${confidence.toFixed(2)} %)`
      : `Clase: ${best.className} | Confianza: ${confidence.toFixed(2)} %`;
    currentResult = {
      archivo: upload.files[0]?.name || 'imagen',
      claseEsperada: expectedClass.value,
      prediccion: best.className.toLowerCase(),
      confianza: confidence.toFixed(2),
      observacion: uncertain ? 'incierto' : (best.className.toLowerCase() === expectedClass.value ? 'acierto' : 'error')
    };
    savedResults.push(currentResult);
    saveResultButton.disabled = false;
    status.textContent = 'Clasificación terminada.';
  } catch (error) {
    status.textContent = 'Ocurrió un error durante la clasificación.';
    result.className = 'uncertain';
    result.textContent = `Detalle: ${error.message}`;
    console.error(error);
  } finally {
    predictButton.disabled = false;
    loadingSpinner.hidden = true;
  }
});

saveResultButton.addEventListener('click', () => {
  if (!savedResults.length) return;
  const header = 'archivo;clase_esperada;prediccion;confianza_porcentaje;resultado_observacion';
  const rows = savedResults.map((item) => [item.archivo, item.claseEsperada, item.prediccion, item.confianza, item.observacion]
    .map(value => `"${String(value).replaceAll('"', '""')}"`).join(';'));
  const blob = new Blob([[header, ...rows].join('\n')], { type: 'text/csv;charset=utf-8' });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = 'test_results.csv';
  link.click();
  URL.revokeObjectURL(link.href);
  status.textContent = `Resultado guardado (${savedResults.length} prueba${savedResults.length === 1 ? '' : 's'}).`;
});

loadModel();
