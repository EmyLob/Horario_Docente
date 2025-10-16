document.addEventListener("DOMContentLoaded", () => {
    const data = JSON.parse(document.getElementById("data-json").textContent);
    const horarios = data.horarios || [];
    const restricciones = data.restricciones || [];
    const horarios_profesores_completos = data.horarios_profesores_completo || [];

    console.log("DATOS CARGADOS:");
    console.log("horarios:", horarios.length);
    console.log("restricciones:", restricciones.length);
    console.log("horarios_profesores_completos:", horarios_profesores_completos.length);

    const selectProfesorFiltro = document.getElementById("profesor_filtro");
    const selectPeriodoFiltro = document.getElementById("periodo_filtro");
    const selectProfesor = document.getElementById("profesor");
    const selectPeriodo = document.getElementById("periodo");
    const selectHorario = document.getElementById("horario");

    // PARA LOS FILTROS (profesor_filtro y periodo_filtro)
    if (selectProfesorFiltro) {
        selectProfesorFiltro.addEventListener("change", function() {
            const profesor = this.value;
            console.log("Filtrando períodos para profesor:", profesor);
            
            selectPeriodoFiltro.innerHTML = '<option value="">Seleccione un periodo</option>';
            
            if (!profesor) return;

            // Obtener períodos únicos del profesor seleccionado
            const periodosUnicos = [...new Set(
                horarios_profesores_completos
                    .filter(h => h.id_profesor == profesor)
                    .map(h => h.periodo)
                    .filter(p => p && p.trim())
            )].sort();

            console.log("Períodos encontrados:", periodosUnicos);

            periodosUnicos.forEach(periodo => {
                const option = document.createElement("option");
                option.value = periodo.trim();
                option.textContent = periodo.trim();
                selectPeriodoFiltro.appendChild(option);
            });
        });
    }

    // PARA EL MODAL (profesor, periodo, horario)
    if (selectProfesor && selectPeriodo && selectHorario) {
        
        function actualizarHorarios() {
            const profesor = selectProfesor.value;
            const periodo = selectPeriodo.value;
            
            console.log("ACTUALIZANDO HORARIOS PARA:", { profesor, periodo });
            
            // Limpiar horarios
            selectHorario.innerHTML = '<option value="">Seleccione un horario</option>';
            
            if (!profesor || !periodo) {
                console.log("Falta profesor o período");
                return;
            }

            // Buscar restricciones para el profesor y período
            let restriccionesFiltradas = restricciones.filter(r => 
                r.id_profesor == profesor && r.periodo == periodo
            );
            
            console.log("Restricciones encontradas:", restriccionesFiltradas);

            // Si no encuentra restricciones exactas, intentar sin guión
            if (restriccionesFiltradas.length === 0) {
                const periodoSinGuion = periodo.replace('-', '');
                restriccionesFiltradas = restricciones.filter(r => 
                    r.id_profesor == profesor && r.periodo == periodoSinGuion
                );
                console.log("Restricciones (sin guión):", restriccionesFiltradas);
            }

            // Si aún no encuentra, intentar con guión agregado
            if (restriccionesFiltradas.length === 0) {
                const periodoConGuion = periodo.includes('-') ? periodo : periodo.replace(/(\d{4})([AB])/, '$1-$2');
                restriccionesFiltradas = restricciones.filter(r => 
                    r.id_profesor == profesor && r.periodo == periodoConGuion
                );
                console.log("Restricciones (con guión):", restriccionesFiltradas);
            }

            if (restriccionesFiltradas.length === 0) {
                console.warn("NO SE ENCONTRARON RESTRICCIONES");
                console.log("Buscando profesor:", profesor, "período:", periodo);
                return;
            }

            // Filtrar horarios por día de semana Y franja si existe el campo dia_semana
            const restriccionesConDia = restriccionesFiltradas.filter(r => r.dia_semana);
            
            if (restriccionesConDia.length > 0) {
                console.log("Filtrando horarios por día de semana y franja");
                
                restriccionesConDia.forEach(r => {
                    const horariosDisponibles = horarios.filter(h => 
                        h.id_franja == r.id_franja && h.dia_semana == r.dia_semana
                    );
                    
                    horariosDisponibles.forEach(h => {
                        const option = document.createElement("option");
                        option.value = h.id_horario;
                        option.textContent = `${h.dia_semana} - ${h.hora}`;
                        selectHorario.appendChild(option);
                    });
                });
            } else {
                // Si no hay campo dia_semana, usar solo franja
                const franjasPermitidas = restriccionesFiltradas.map(r => r.id_franja);
                console.log("Franjas permitidas:", franjasPermitidas);

                const horariosDisponibles = horarios.filter(h => 
                    franjasPermitidas.includes(h.id_franja)
                );
                
                console.log("Horarios disponibles:", horariosDisponibles);

                horariosDisponibles.forEach(h => {
                    const option = document.createElement("option");
                    option.value = h.id_horario;
                    option.textContent = `${h.dia_semana} - ${h.hora}`;
                    selectHorario.appendChild(option);
                });
            }

            console.log("TOTAL HORARIOS AGREGADOS:", selectHorario.options.length - 1);
        }

        selectProfesor.addEventListener("change", actualizarHorarios);
        selectPeriodo.addEventListener("change", actualizarHorarios);
    }

    // RESTAURAR SELECCIÓN DE FILTROS AL CARGAR LA PÁGINA
    window.addEventListener("load", function() {
        const urlParams = new URLSearchParams(window.location.search);
        const profesorParam = urlParams.get('profesor');
        const periodoParam = urlParams.get('periodo');
        
        if (profesorParam && selectProfesorFiltro) {
            console.log("Restaurando filtro profesor:", profesorParam);
            selectProfesorFiltro.value = profesorParam;
            
            // Trigger change para cargar períodos
            selectProfesorFiltro.dispatchEvent(new Event('change'));
            
            // Esperar un momento para que se carguen los períodos
            setTimeout(() => {
                if (periodoParam && selectPeriodoFiltro) {
                    console.log("Restaurando filtro período:", periodoParam);
                    selectPeriodoFiltro.value = periodoParam;
                }
            }, 100);
        }
    });
});