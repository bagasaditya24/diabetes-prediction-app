
<script setup>
import { reactive, ref } from 'vue'

const form = reactive({
  pregnancies: 2,
  glucose: 148,
  blood_pressure: 72,
  skin_thickness: 35,
  insulin: 120,
  bmi: 33.6,
  pedigree: 0.627,
  age: 50
})

const loading = ref(false)
const errorMsg = ref('')
const result = ref(null)

const fillSample = (type) => {
  errorMsg.value = ''
  result.value = null

  if (type === 'risk') {
    Object.assign(form, {
      pregnancies: 4,
      glucose: 168,
      blood_pressure: 84,
      skin_thickness: 36,
      insulin: 185,
      bmi: 35.8,
      pedigree: 0.78,
      age: 52
    })
  } else {
    Object.assign(form, {
      pregnancies: 1,
      glucose: 92,
      blood_pressure: 68,
      skin_thickness: 22,
      insulin: 78,
      bmi: 23.4,
      pedigree: 0.24,
      age: 26
    })
  }
}

const handlePredict = async () => {
  loading.value = true
  errorMsg.value = ''

  try {
    const res = await fetch('http://127.0.0.1:8000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form)
    })

    if (!res.ok) throw new Error('Gagal terhubung ke server API')

    result.value = await res.json()
  } catch (err) {
    errorMsg.value =
      'Pastikan server FastAPI (port 8000) sudah berjalan.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-[#F5F8F7] text-slate-800">

    <!-- Navbar -->
    <nav class="bg-white border-b border-slate-100">
      <div class="max-w-7xl mx-auto px-5 md:px-8 h-20 flex items-center justify-between">

        <div class="flex items-center gap-3">
          <div class="w-11 h-11 rounded-2xl bg-emerald-600 flex items-center justify-center text-white shadow-lg shadow-emerald-600/20">
            <svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z"/>
              <path d="M12 8v8M8 12h8"/>
            </svg>
          </div>

          <div>
            <h1 class="font-bold text-lg tracking-tight">
              Puskesmas<span class="text-emerald-600"> Jaka Kencana</span>
            </h1>
            <p class="text-[11px] text-slate-400 font-medium">
              HEALTH RISK ANALYTICS
            </p>
          </div>
        </div>

        <div class="hidden sm:flex items-center gap-2 text-xs font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 px-4 py-2 rounded-full">
          <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
          Machine Learning System Active
        </div>

        <div class="text-xs text-slate-400 font-medium">
          Screening Platform
        </div>
      </div>
    </nav>

    <main class="max-w-7xl mx-auto px-5 md:px-8 py-10">

      <!-- Page Heading -->
      <section class="mb-9">
        <div class="flex flex-col lg:flex-row lg:items-end justify-between gap-5">

          <div>
            <div class="flex items-center gap-2 text-emerald-600 text-xs font-bold uppercase tracking-[0.15em] mb-3">
              <span class="w-7 h-[2px] bg-emerald-500"></span>
              Health Assessment
            </div>

            <h2 class="text-3xl md:text-4xl font-bold tracking-tight text-slate-900">
              Sistem Deteksi Dini
              <span class="text-emerald-600">Risiko Diabetes.</span>
            </h2>

            <p class="text-slate-500 mt-3 text-sm md:text-base max-w-2xl leading-relaxed">
              Analisis parameter klinis untuk membantu mengidentifikasi
              potensi risiko diabetes menggunakan teknologi Machine Learning.
            </p>
          </div>

          <div class="bg-white border border-slate-200 rounded-2xl px-5 py-4 flex items-center gap-3 shadow-sm">
            <div class="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
              <svg xmlns="http://www.w3.org/2000/svg" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 2v20M2 12h20"/>
                <circle cx="12" cy="12" r="9"/>
              </svg>
            </div>
            <div>
              <p class="text-[11px] text-slate-400 font-semibold uppercase tracking-wider">Model Algorithm</p>
              <p class="text-sm font-bold text-slate-800">Random Forest</p>
              <p class="text-[10px] text-slate-400">Pruned Model</p>
            </div>
          </div>

        </div>
      </section>

      <!-- Sample Data -->
      <section class="bg-white border border-slate-200 rounded-2xl p-5 mb-6 shadow-sm">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">

          <div>
            <h3 class="font-bold text-sm text-slate-800">Quick Sample Data</h3>
            <p class="text-xs text-slate-400 mt-1">
              Gunakan data simulasi untuk mencoba sistem prediksi.
            </p>
          </div>

          <div class="flex flex-wrap gap-3">
            <button
              @click="fillSample('normal')"
              type="button"
              class="flex items-center gap-2 px-5 py-2.5 rounded-xl border border-emerald-200 bg-emerald-50 text-emerald-700 text-xs font-bold hover:bg-emerald-100 transition"
            >
              <span class="w-2 h-2 rounded-full bg-emerald-500"></span>
              Contoh Normal
            </button>

            <button
              @click="fillSample('risk')"
              type="button"
              class="flex items-center gap-2 px-5 py-2.5 rounded-xl border border-rose-200 bg-rose-50 text-rose-700 text-xs font-bold hover:bg-rose-100 transition"
            >
              <span class="w-2 h-2 rounded-full bg-rose-500"></span>
              Contoh Berisiko
            </button>
          </div>
        </div>
      </section>

      <!-- Main Content -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">

        <!-- Form -->
        <section class="lg:col-span-8 bg-white border border-slate-200 rounded-3xl shadow-sm overflow-hidden">

          <div class="px-6 md:px-8 py-6 border-b border-slate-100">
            <div class="flex items-center gap-3">
              <div class="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center">
                <svg xmlns="http://www.w3.org/2000/svg" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M9 12h6m-3-3v6"/>
                  <rect width="18" height="18" x="3" y="3" rx="3"/>
                </svg>
              </div>

              <div>
                <h3 class="font-bold text-lg text-slate-900">
                  Parameter Klinis Pasien
                </h3>
                <p class="text-xs text-slate-400 mt-1">
                  Lengkapi seluruh data untuk melakukan analisis.
                </p>
              </div>
            </div>
          </div>

          <form @submit.prevent="handlePredict" class="p-6 md:p-8">

            <!-- Group 1 -->
            <div class="mb-8">
              <div class="flex items-center gap-2 mb-5">
                <span class="w-6 h-6 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center text-xs font-bold">01</span>
                <h4 class="text-sm font-bold text-slate-800">Data Fisik & Demografi</h4>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Age <span class="text-slate-400 font-normal">(Usia Tahun)</span>
                  </label>
                  <input v-model.number="form.age" type="number" step="1" min="1" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Pregnancies <span class="text-slate-400 font-normal">(Jumlah Kehamilan)</span>
                  </label>
                  <input v-model.number="form.pregnancies" type="number" step="1" min="0" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    BMI <span class="text-slate-400 font-normal">(Indeks Massa Tubuh)</span>
                  </label>
                  <input v-model.number="form.bmi" type="number" step="any" min="1" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Skin Thickness <span class="text-slate-400 font-normal">(mm)</span>
                  </label>
                  <input v-model.number="form.skin_thickness" type="number" step="any" min="1" required
                    class="health-input"/>
                </div>

              </div>
            </div>

            <div class="border-t border-slate-100 my-7"></div>

            <!-- Group 2 -->
            <div class="mb-8">
              <div class="flex items-center gap-2 mb-5">
                <span class="w-6 h-6 rounded-lg bg-rose-50 text-rose-600 flex items-center justify-center text-xs font-bold">02</span>
                <h4 class="text-sm font-bold text-slate-800">Parameter Metabolik</h4>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Glucose <span class="text-slate-400 font-normal">(mg/dL)</span>
                  </label>
                  <input v-model.number="form.glucose" type="number" step="any" min="1" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Blood Pressure <span class="text-slate-400 font-normal">(mm Hg)</span>
                  </label>
                  <input v-model.number="form.blood_pressure" type="number" step="any" min="1" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Insulin <span class="text-slate-400 font-normal">(mu U/ml)</span>
                  </label>
                  <input v-model.number="form.insulin" type="number" step="any" min="1" required
                    class="health-input"/>
                </div>

                <div>
                  <label class="block text-xs font-semibold text-slate-600 mb-2">
                    Diabetes Pedigree Function
                  </label>
                  <input v-model.number="form.pedigree" type="number" step="any" min="0" required
                    class="health-input"/>
                </div>

              </div>
            </div>

            <!-- Submit -->
            <div class="border-t border-slate-100 pt-6">

              <button
                type="submit"
                :disabled="loading"
                class="w-full flex items-center justify-center gap-3 bg-emerald-600 hover:bg-emerald-700 disabled:bg-slate-400 text-white font-bold py-4 px-6 rounded-2xl shadow-lg shadow-emerald-600/20 transition duration-200"
              >
                <svg v-if="!loading" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M12 3v18M3 12h18"/>
                </svg>

                <span v-if="loading" class="animate-spin rounded-full border-2 border-white/30 border-t-white w-5 h-5"></span>

                {{ loading ? 'Memproses Prediksi...' : 'Analisis Risiko Diabetes' }}
              </button>

              <p v-if="errorMsg" class="mt-4 text-xs text-rose-600 bg-rose-50 border border-rose-200 rounded-xl p-4">
                {{ errorMsg }}
              </p>

              <p class="text-center text-[11px] text-slate-400 mt-4">
                Pastikan data yang dimasukkan sesuai dengan hasil pemeriksaan pasien.
              </p>
            </div>

          </form>
        </section>

        <!-- Result -->
        <aside class="lg:col-span-4 space-y-5">

          <section class="bg-white border border-slate-200 rounded-3xl shadow-sm overflow-hidden">

            <div class="px-6 py-6 border-b border-slate-100">
              <h3 class="font-bold text-lg text-slate-900">
                Hasil Analisis
              </h3>
              <p class="text-xs text-slate-400 mt-1">
                Hasil klasifikasi model Machine Learning.
              </p>
            </div>

            <div class="p-6">

              <!-- Empty State -->
              <div v-if="!result" class="text-center py-10">

                <div class="w-20 h-20 rounded-3xl bg-emerald-50 text-emerald-500 flex items-center justify-center mx-auto mb-5">
                  <svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M12 8v4l3 3"/>
                    <circle cx="12" cy="12" r="9"/>
                  </svg>
                </div>

                <h4 class="font-bold text-slate-800 text-sm">
                  Menunggu Analisis
                </h4>

                <p class="text-xs text-slate-400 leading-relaxed mt-2 max-w-[220px] mx-auto">
                  Masukkan parameter klinis dan jalankan prediksi untuk melihat hasil analisis.
                </p>
              </div>

              <!-- Prediction Result -->
              <div v-else class="space-y-6">

                <div
                  :class="result.prediction === 1
                    ? 'bg-rose-50 border-rose-200'
                    : 'bg-emerald-50 border-emerald-200'"
                  class="rounded-2xl border p-5 text-center"
                >

                  <div
                    :class="result.prediction === 1
                      ? 'bg-rose-100 text-rose-600'
                      : 'bg-emerald-100 text-emerald-600'"
                    class="w-12 h-12 rounded-2xl mx-auto flex items-center justify-center mb-3"
                  >
                    <svg xmlns="http://www.w3.org/2000/svg" width="25" height="25" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="m9 12 2 2 4-4"/>
                      <circle cx="12" cy="12" r="9"/>
                    </svg>
                  </div>

                  <p class="text-[10px] uppercase tracking-[0.15em] font-bold opacity-60">
                    Status Klasifikasi
                  </p>

                  <h4 class="text-xl font-bold mt-2"
                    :class="result.prediction === 1 ? 'text-rose-700' : 'text-emerald-700'">
                    {{ result.label }}
                  </h4>
                </div>

                <!-- Probability -->
                <div>
                  <div class="flex justify-between items-center mb-3">
                    <span class="text-xs font-bold text-slate-600">
                      Probabilitas Risiko
                    </span>

                    <span class="text-lg font-bold text-slate-900">
                      {{ result.probability }}%
                    </span>
                  </div>

                  <div class="w-full h-3 bg-slate-100 rounded-full overflow-hidden">
                    <div
                      :class="result.prediction === 1 ? 'bg-rose-500' : 'bg-emerald-500'"
                      class="h-full rounded-full transition-all duration-700"
                      :style="{ width: Math.min(100, Math.max(0, Number(result.probability))) + '%' }"
                    ></div>
                  </div>
                </div>

                <!-- Clinical Flags -->
                <div class="border-t border-slate-100 pt-5">

                  <h4 class="text-xs font-bold text-slate-800 mb-4">
                    Indikator Klinis Otomatis
                  </h4>

                  <div class="space-y-3">

                    <div class="flex justify-between items-center gap-2">
                      <span class="text-xs text-slate-500">
                        Glukosa Puasa Tinggi
                      </span>

                      <span
                        :class="result.clinical_flags.high_glucose
                          ? 'bg-rose-50 text-rose-600'
                          : 'bg-emerald-50 text-emerald-600'"
                        class="text-[10px] font-bold px-3 py-1.5 rounded-full"
                      >
                        {{ result.clinical_flags.high_glucose ? 'Ya' : 'Tidak' }}
                      </span>
                    </div>

                    <div class="flex justify-between items-center gap-2">
                      <span class="text-xs text-slate-500">
                        Kategori Obesitas (BMI)
                      </span>

                      <span
                        :class="result.clinical_flags.obese_bmi
                          ? 'bg-rose-50 text-rose-600'
                          : 'bg-emerald-50 text-emerald-600'"
                        class="text-[10px] font-bold px-3 py-1.5 rounded-full"
                      >
                        {{ result.clinical_flags.obese_bmi ? 'Ya' : 'Tidak' }}
                      </span>
                    </div>

                  </div>
                </div>

              </div>
            </div>
          </section>

          <!-- Model Information -->
          <section class="bg-[#102D27] rounded-3xl p-6 text-white relative overflow-hidden">

            <div class="absolute -right-8 -top-8 w-32 h-32 rounded-full bg-emerald-400/10 blur-2xl"></div>

            <div class="relative">
              <div class="flex items-center gap-2 mb-4">
                <div class="w-8 h-8 bg-white/10 rounded-xl flex items-center justify-center">
                  <svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M12 2 3 7v10l9 5 9-5V7l-9-5Z"/>
                    <path d="m3 7 9 5 9-5M12 22V12"/>
                  </svg>
                </div>
                <span class="text-xs font-bold">Model Information</span>
              </div>

              <h4 class="text-lg font-bold">
                Random Forest
              </h4>

              <p class="text-xs text-emerald-100/70 mt-2 leading-relaxed">
                Sistem klasifikasi berbasis Machine Learning dengan model Random Forest (Pruned).
              </p>

              <div class="border-t border-white/10 mt-5 pt-4 flex justify-between text-xs">
                <span class="text-emerald-100/60">Deployment</span>
                <span class="font-semibold">FastAPI + Vue 3</span>
              </div>
            </div>
          </section>

        </aside>
      </div>

      <!-- Disclaimer -->
      <footer class="mt-8 bg-amber-50 border border-amber-100 rounded-2xl p-5 flex gap-4">
        <div class="w-9 h-9 shrink-0 rounded-xl bg-amber-100 text-amber-600 flex items-center justify-center">
          <svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"/>
            <path d="M12 8v4m0 4h.01"/>
          </svg>
        </div>

        <div>
          <h4 class="text-xs font-bold text-amber-800">
            Informasi Penting
          </h4>

          <p class="text-xs text-amber-700/80 mt-1 leading-relaxed">
            Hasil skrining ini berbasis model Machine Learning dan bukan pengganti diagnosis medis dokter. Hasil prediksi tidak dapat digunakan sebagai diagnosis diabetes secara mandiri.
          </p>
        </div>
      </footer>

      <div class="text-center py-7 text-[11px] text-slate-400">
        Puskesmas Jaka Kencana • Sistem Deteksi Dini Risiko Diabetes
      </div>

    </main>
  </div>
</template>

<style scoped>
.health-input {
  width: 100%;
  padding: 13px 15px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 500;
  color: #1e293b;
  outline: none;
  transition: all 0.2s ease;
}

.health-input:hover {
  border-color: #a7f3d0;
  background: #ffffff;
}

.health-input:focus {
  border-color: #10b981;
  background: #ffffff;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.12);
}

.health-input:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

button:focus-visible {
  outline: 3px solid rgba(16, 185, 129, 0.35);
  outline-offset: 3px;
}
</style>
