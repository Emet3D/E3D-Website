/* emet3d — main.js
   Todo lo que se mueve en la página. Sin librerías.
   Si algo falla, mirá la consola: casi todo pasa por acá. */
(function () {
  "use strict";

  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fino = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* nav */
  const nav = $(".nav");
  const progreso = $(".progreso__barra");
  const actualizarScroll = () => {
    const y = window.scrollY || document.documentElement.scrollTop;
    if (nav) nav.classList.toggle("esta-scrolleado", y > 32);
    if (progreso) {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      progreso.style.transform = "scaleX(" + (max > 0 ? Math.min(y / max, 1) : 0) + ")";
    }
  };
  actualizarScroll();
  window.addEventListener("scroll", actualizarScroll, { passive: true });
  window.addEventListener("resize", actualizarScroll);

  /* menú móvil */
  const burger = $(".nav__burger");
  const menu = $(".menu-movil");
  if (burger && menu) {
    const cerrar = () => {
      nav.classList.remove("abierto");
      menu.classList.remove("abierto");
      burger.setAttribute("aria-expanded", "false");
      document.body.style.overflow = "";
    };
    const alternar = () => {
      const abierto = menu.classList.toggle("abierto");
      nav.classList.toggle("abierto", abierto);
      burger.setAttribute("aria-expanded", abierto ? "true" : "false");
      document.body.style.overflow = abierto ? "hidden" : "";
    };
    burger.addEventListener("click", alternar);
    $$("a", menu).forEach((a) => a.addEventListener("click", cerrar));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && menu.classList.contains("abierto")) cerrar();
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 900 && menu.classList.contains("abierto")) cerrar();
    });
  }

  /* aparición al scrollear */
  const revelables = $$("[data-reveal]");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entradas) => {
        entradas.forEach((entrada) => {
          /* Se agrega y se quita: así el efecto se repite cada vez que
             la sección vuelve a entrar en pantalla. */
          if (entrada.isIntersecting) {
            entrada.target.classList.add("visible");
          } else {
            entrada.target.classList.remove("visible");
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -7% 0px" }
    );
    revelables.forEach((el) => io.observe(el));
  } else {
    revelables.forEach((el) => el.classList.add("visible"));
  }

  /* tilt con el mouse */
  if (fino && !reduce) {
    $$("[data-tilt]").forEach((el) => {
      const fuerza = parseFloat(el.dataset.tilt) || 6;
      const marco = $(".media__marco", el);
      const maquina = $(".escenario__maquina", el);
      const destino = marco || maquina || el;
      let frame = null;

      el.addEventListener("pointermove", (e) => {
        if (frame) return;
        frame = requestAnimationFrame(() => {
          const r = el.getBoundingClientRect();
          const x = (e.clientX - r.left) / r.width - 0.5;
          const y = (e.clientY - r.top) / r.height - 0.5;
          if (marco) {
            marco.style.setProperty("--mx", (-y * fuerza).toFixed(2) + "deg");
            marco.style.setProperty("--my", (x * fuerza).toFixed(2) + "deg");
          } else {
            destino.style.setProperty("--tx", (-y * fuerza).toFixed(2) + "deg");
            destino.style.setProperty("--ty", (x * fuerza).toFixed(2) + "deg");
          }
          frame = null;
        });
      });

      el.addEventListener("pointerleave", () => {
        if (marco) {
          marco.style.setProperty("--mx", "0deg");
          marco.style.setProperty("--my", "0deg");
        } else {
          destino.style.setProperty("--tx", "0deg");
          destino.style.setProperty("--ty", "0deg");
        }
      });
    });
  }

  /* paralaje del logo (hero) */
  const hero = $(".hero");
  const logoInner = $(".hero__logo-inner");
  if (hero && logoInner && fino && !reduce) {
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      logoInner.style.setProperty("--rx", (-y * 8).toFixed(2) + "deg");
      logoInner.style.setProperty("--ry", (x * 10).toFixed(2) + "deg");
    });
    hero.addEventListener("pointerleave", () => {
      logoInner.style.setProperty("--rx", "0deg");
      logoInner.style.setProperty("--ry", "0deg");
    });
  }

  /* paralaje */
  const paralajes = $$("[data-paralaje]");
  if (paralajes.length && !reduce) {
    let ticking = false;
    const mover = () => {
      const alto = window.innerHeight;
      paralajes.forEach((el) => {
        const r = el.getBoundingClientRect();
        const velocidad = parseFloat(el.dataset.paralaje) || 0.1;
        const centro = r.top + r.height / 2;
        const desplazamiento = (alto / 2 - centro) * velocidad;
        el.style.transform = "translate3d(0," + desplazamiento.toFixed(1) + "px,0)";
      });
      ticking = false;
    };
    window.addEventListener(
      "scroll",
      () => {
        if (!ticking) {
          ticking = true;
          requestAnimationFrame(mover);
        }
      },
      { passive: true }
    );
    mover();
  }

  /* luz que sigue al mouse */
  const luz = $(".luz-cursor");
  if (luz && fino && !reduce) {
    document.body.classList.add("con-puntero");
    let lx = window.innerWidth / 2;
    let ly = window.innerHeight / 2;
    let tx = lx;
    let ty = ly;
    window.addEventListener(
      "pointermove",
      (e) => {
        tx = e.clientX;
        ty = e.clientY;
      },
      { passive: true }
    );
    const animar = () => {
      lx += (tx - lx) * 0.12;
      ly += (ty - ly) * 0.12;
      luz.style.transform = "translate3d(" + lx + "px," + ly + "px,0) translate(-50%,-50%)";
      requestAnimationFrame(animar);
    };
    animar();
  }

  /* catálogo: filtros y búsqueda
     Filtros por tipo + tema + búsqueda por nombre/descripción. Cada pieza
     aparece una sola vez; los dos ejes se combinan. */
  const listaCatalogo = $("#catalogo-lista");
  if (listaCatalogo) {
    const piezas = $$(".pieza", listaCatalogo);
    const secciones = $$(".catalogo-seccion", listaCatalogo);
    const filtrosTipo = $$("[data-filtro-tipo]");
    const filtrosTema = $$("[data-filtro-tema]");
    const buscador = $("#buscar");
    const cuenta = $("[data-cuenta]");
    const etiquetaCuenta = $("[data-cuenta-label]");
    const vacio = $(".catalogo-vacio");
    let tipoActual = "todos";
    let temaActual = "todos";

    // Búsqueda sin acentos: "corazon" también encuentra "corazón".
    const normalizar = (txt) =>
      (txt || "")
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLowerCase()
        .trim();

    // Acá se decide qué se ve: tipo, tema y búsqueda.
    const aplicar = () => {
      const q = normalizar(buscador && buscador.value);
      let visibles = 0;

      secciones.forEach((seccion) => {
        let enSeccion = 0;
        $$(".pieza", seccion).forEach((pieza) => {
          const coincideTipo =
            tipoActual === "todos" || pieza.dataset.tipo === tipoActual;
          const coincideTema =
            temaActual === "todos" || pieza.dataset.tema === temaActual;
          const texto = normalizar(
            (pieza.dataset.nombre || "") + " " +
            (pieza.dataset.cat || "") + " " +
            (pieza.dataset.temaLabel || "") + " " +
            (pieza.dataset.desc || "")
          );
          const coincideBusqueda = !q || texto.includes(q);
          const mostrar = coincideTipo && coincideTema && coincideBusqueda;

          pieza.classList.toggle("oculta", !mostrar);
          pieza.classList.remove("aparece");
          if (mostrar) {
            enSeccion += 1;
            void pieza.offsetWidth; // para que la animación se repita
            pieza.classList.add("aparece");
          }
        });

        seccion.hidden = enSeccion === 0;
        const contadorSeccion = $("[data-seccion-cuenta]", seccion);
        if (contadorSeccion) contadorSeccion.textContent = String(enSeccion);
        visibles += enSeccion;
      });

      if (cuenta) cuenta.textContent = String(visibles).padStart(2, "0");
      if (etiquetaCuenta) {
        etiquetaCuenta.textContent =
          q || tipoActual !== "todos" || temaActual !== "todos"
            ? "piezas encontradas"
            : "piezas en el catálogo";
      }
      if (vacio) vacio.hidden = visibles !== 0;
      window.dispatchEvent(new Event("catalogo:actualizado"));
    };

    const setFiltroEje = (eje, valor) => {
      if (eje === "tipo") tipoActual = valor;
      else temaActual = valor;
      const grupo = eje === "tipo" ? filtrosTipo : filtrosTema;
      grupo.forEach((boton) => {
        const dato =
          eje === "tipo" ? boton.dataset.filtroTipo : boton.dataset.filtroTema;
        const activo = dato === valor;
        boton.setAttribute("aria-pressed", String(activo));
        boton.classList.toggle("activo", activo);
      });
      aplicar();
    };

    filtrosTipo.forEach((boton) => {
      boton.addEventListener("click", () =>
        setFiltroEje("tipo", boton.dataset.filtroTipo || "todos")
      );
    });
    filtrosTema.forEach((boton) => {
      boton.addEventListener("click", () =>
        setFiltroEje("tema", boton.dataset.filtroTema || "todos")
      );
    });

    if (buscador) buscador.addEventListener("input", aplicar);

    // Si venís de un link a una sección, dejo ese tipo activo.
    if (location.hash.indexOf("#seccion-") === 0) {
      const seccion = document.querySelector(location.hash);
      if (seccion && seccion.dataset.tipo) {
        setFiltroEje("tipo", seccion.dataset.tipo);
        window.setTimeout(() => {
          seccion.scrollIntoView({
            behavior: reduce ? "auto" : "smooth",
            block: "start",
          });
        }, 120);
      } else {
        aplicar();
      }
    } else {
      aplicar();
    }

    /* ficha de la pieza */
    const dialogo = $("#dialogo-pieza");
    if (dialogo && typeof dialogo.showModal === "function") {
      const img = $("img", dialogo);
      const titulo = $("[data-dialogo-titulo]", dialogo);
      const cat = $("[data-dialogo-cat]", dialogo);
      const desc = $("[data-dialogo-desc]", dialogo);
      const cta = $("[data-dialogo-cta]", dialogo);
      let disparador = null;

      const abrir = (pieza) => {
        const nombre = pieza.dataset.nombre || "Pieza";
        const ruta = pieza.dataset.img || "";

        // Ojo: solo dejo pasar imágenes del catálogo.
        if (!/^assets\/img\/catalogo\/[a-z0-9-]+\.png$/.test(ruta)) return;

        img.src = ruta;
        img.alt = nombre;
        titulo.textContent = nombre;
        cat.textContent = pieza.dataset.cat || "";
        // TODO: cuando haya precios, se muestran acá.
        desc.textContent =
          pieza.dataset.desc ||
          "Impreso en PLA o PETG, con terminación y color a elección. Consultanos por tamaños, cantidades y plazos.";
        cta.href = "https://ig.me/m/emet3d";
        cta.dataset.igMensaje =
          "¡Hola emet3d! Vengo del catálogo. Me interesa " + nombre +
          (pieza.dataset.cat ? " (" + pieza.dataset.cat + ")" : "") +
          ". ¿Me pasás opciones y precio?";

        disparador = pieza;
        dialogo.showModal();
        document.body.style.overflow = "hidden";
      };

      const cerrar = () => dialogo.close();

      piezas.forEach((pieza) =>
        pieza.addEventListener("click", () => abrir(pieza))
      );

      $(".dialogo__cerrar", dialogo).addEventListener("click", cerrar);
      dialogo.addEventListener("click", (e) => {
        if (e.target === dialogo) cerrar();
      });
      dialogo.addEventListener("close", () => {
        document.body.style.overflow = "";
        if (disparador) {
          disparador.focus();
          disparador = null;
        }
      });
    }
  }

  /* flecha de secciones
     Botón fijo a la derecha: avanza a la próxima sección con scroll animado
     mediante requestAnimationFrame (easing). En la última, vuelve arriba. */
  const flecha = $(".flecha-scroll");
  if (flecha) {
    const esCatalogo = !!$("#catalogo-lista");
    const badgeFlecha = $("[data-flecha-badge]", flecha);
    let destinos = [];
    let actual = 0;
    let viajando = false;

    const listaDestinos = () => {
      if (esCatalogo) {
        const visibles = $$(".catalogo-seccion")
          .filter((s) => !s.hidden)
          .map((s) => ({ id: s.id, nombre: s.dataset.seccion || "Sección" }));
        return [{ id: "catalogo", nombre: "Catálogo" }, ...visibles];
      }
      return [
        { id: "inicio", nombre: "Inicio" },
        { id: "taller", nombre: "El taller" },
        { id: "organico", nombre: "Diseño orgánico" },
        { id: "parametrico", nombre: "Diseño paramétrico" },
        { id: "catalogo", nombre: "Catálogo" },
        { id: "contacto", nombre: "Contacto" },
      ];
    };

    const medirFlecha = () => {
      destinos = listaDestinos();
      const y = window.scrollY + window.innerHeight * 0.35;
      actual = 0;
      destinos.forEach((d, i) => {
        const el = document.getElementById(d.id);
        if (!el) return;
        const top = el.getBoundingClientRect().top + window.scrollY;
        if (top <= y) actual = i;
      });

      const siguiente = destinos[actual + 1];
      const enFinal = actual >= destinos.length - 1;
      if (badgeFlecha) {
        badgeFlecha.textContent =
          String(actual + 1).padStart(2, "0") + "/" +
          String(destinos.length).padStart(2, "0");
      }
      flecha.setAttribute(
        "aria-label",
        enFinal ? "Volver arriba" : "Ir a " + (siguiente ? siguiente.nombre : "Inicio")
      );
      flecha.classList.toggle("esta-arriba", enFinal);

      // En celular no la muestro sobre el hero: aparecía encima del botón
      // "Conocer el taller". Recién aparece cuando ya scrolleaste.
      const oculta = window.innerWidth <= 900 && window.scrollY < 160;
      flecha.classList.toggle("oculta", oculta);
      flecha.tabIndex = oculta ? -1 : 0;
      flecha.setAttribute("aria-hidden", String(oculta));
    };

    const scrollSuave = (destino) => {
      const inicio = window.scrollY;
      const distancia = destino - inicio;
      if (Math.abs(distancia) < 2) return;
      const duracion = Math.min(1100, Math.max(550, Math.abs(distancia) * 0.35));
      const t0 = performance.now();
      const ease = (t) =>
        t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      viajando = true;
      flecha.classList.add("viajando");
      const paso = (ahora) => {
        const p = Math.min(1, (ahora - t0) / duracion);
        window.scrollTo(0, inicio + distancia * ease(p));
        if (p < 1) {
          requestAnimationFrame(paso);
        } else {
          viajando = false;
          flecha.classList.remove("viajando");
          window.setTimeout(medirFlecha, 80);
        }
      };
      requestAnimationFrame(paso);
    };

    flecha.addEventListener("click", () => {
      if (viajando) return;
      const siguiente = destinos[actual + 1];
      const el = siguiente ? document.getElementById(siguiente.id) : null;
      let destino = 0;
      if (el) {
        /* Centra el contenido de la sección debajo del navbar. Si la
           sección es más alta que la pantalla, la alinea arriba. */
        const bloque = el.querySelector(".wrap") || el;
        const r = bloque.getBoundingClientRect();
        const nav = 84;
        const aire = 16;
        const disponible = window.innerHeight - nav - aire;
        const topBloque = r.top + window.scrollY;
        if (r.height <= disponible) {
          destino = topBloque - nav - (disponible - r.height) / 2;
        } else {
          const margen = parseFloat(getComputedStyle(el).scrollMarginTop) || nav;
          destino = el.getBoundingClientRect().top + window.scrollY - margen;
        }
      }
      scrollSuave(Math.max(0, destino));
      flecha.classList.remove("pulso");
      void flecha.offsetWidth;
      flecha.classList.add("pulso");
      window.setTimeout(() => flecha.classList.remove("pulso"), 550);
    });

    window.addEventListener("scroll", medirFlecha, { passive: true });
    window.addEventListener("resize", medirFlecha);
    window.addEventListener("catalogo:actualizado", medirFlecha);
    medirFlecha();
  }

  /* mensaje para Instagram: copio y abro el chat */
  const aviso = $("[data-aviso]");
  let avisoTimer = null;
  const mostrarAviso = (texto) => {
    if (!aviso) return;
    aviso.textContent = texto;
    aviso.classList.add("visible");
    clearTimeout(avisoTimer);
    avisoTimer = setTimeout(() => aviso.classList.remove("visible"), 4500);
  };
  const copiarTexto = (texto) => {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(texto).catch(() => {});
    } else {
      const area = document.createElement("textarea");
      area.value = texto;
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      try { document.execCommand("copy"); } catch (e) {}
      area.remove();
    }
  };
  $$("[data-ig-mensaje]").forEach((enlace) => {
    enlace.addEventListener("click", () => {
      const msg = enlace.dataset.igMensaje;
      if (!msg) return;
      copiarTexto(msg);
      mostrarAviso("Mensaje copiado. Pegalo en el chat de Instagram.");
    });
  });

  /* año del footer */
  $$("[data-anio]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
})();
