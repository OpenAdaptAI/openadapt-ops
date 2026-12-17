/* Progressive enhancement for the workflow maps and detailed architecture SVGs. */
(function () {
  function element(tag, text, className) {
    const item = document.createElement(tag);
    if (text) item.textContent = text;
    if (className) item.className = className;
    return item;
  }

  function bindDiagram(frame) {
    const sources = [...frame.querySelectorAll("[data-command]")];
    if (!sources.length || frame.dataset.oaBound) return;
    frame.dataset.oaBound = "1";
    const svg = frame.querySelector("svg");
    const caption = frame.querySelector("figcaption");
    const panel = element("div", "", "oa-detail");
    panel.setAttribute("aria-live", "polite");
    panel.setAttribute("aria-atomic", "true");
    caption.before(panel);
    const stack = element("div", "", "oa-stack");
    if (svg) {
      svg.setAttribute("role", "group");
      svg.after(stack);
    }

    let current;
    function placePanel() {
      // Keep the details next to the active step in a tall stack, including
      // after a phone rotation or a change in the width of the sidebars.
      // Moving a link on focus can interrupt the click that follows.
      if (!svg) return;
      const button = current.button;
      const compact = getComputedStyle(button).getPropertyValue("--oa-stacked").trim() === "1";
      if (compact && button.nextElementSibling !== panel) button.after(panel);
      if (!compact && panel.nextElementSibling !== caption) caption.before(panel);
    }

    const stages = sources.map(source => {
      const {command, input, outcome, guide} = source.dataset;
      const name = (source.querySelector("strong, .oa-svg-title") || source.querySelector("text")).textContent;
      const link = guide || source.getAttribute("href");
      const button = svg ? element("button", "", "oa-stage") : source;
      const controls = [button];
      if (svg) {
        button.type = "button";
        // The compact list and the original map share the same stage data.
        button.append(element("strong", name), element("small", input));
        stack.append(button);
        source.setAttribute("tabindex", "0");
        source.setAttribute("role", "button");
        source.setAttribute("aria-label", name);
        source.addEventListener("keydown", event => {
          if (event.key !== "Enter" && event.key !== " ") return;
          event.preventDefault();
          select(stage);
        });
        controls.push(source);
      }
      const stage = {button, controls, name, command, input, outcome, link};
      if (svg) {
        controls.forEach(control => control.addEventListener("click", () => select(stage)));
      } else {
        // Keep native links, including keyboard and open-in-new-tab behavior.
        source.addEventListener("focus", () => select(stage));
        source.addEventListener("mouseenter", () => select(stage));
      }
      return stage;
    });

    if (svg && typeof ResizeObserver !== "undefined") new ResizeObserver(placePanel).observe(frame);

    function select(stage) {
      current = stage;
      placePanel();
      for (const item of stages) {
        for (const control of item.controls) {
          control.classList.toggle("is-active", stage === item);
          if (svg) control.setAttribute("aria-pressed", String(stage === item));
        }
      }
      const heading = element("strong", stage.name);
      panel.replaceChildren(heading);
      if (svg) {
        const guide = element("a", "Open guide →");
        guide.setAttribute("href", stage.link);
        panel.append(guide);
      }
      const body = element("dl");
      for (const [label, value] of [["Command", stage.command], ["Input", stage.input], ["Outcome", stage.outcome]]) {
        const entry = element("div");
        const description = element("dd");
        description.append(label === "Command" ? element("code", value) : value);
        entry.append(element("dt", label), description);
        body.append(entry);
      }
      panel.append(body);
    }

    const cases = stages.filter(stage => stage.button.hasAttribute("data-case"));
    if (!cases.length) {
      select(stages[0]);
      return;
    }

    const choices = element("div", "", "oa-scenarios");
    choices.setAttribute("role", "group");
    choices.setAttribute("aria-label", "Choose a save scenario");
    frame.prepend(choices);
    const labels = {correct: "Correct record", wrong: "Wrong record", uncertain: "Save could not be confirmed"};
    function choose(selected) {
      const key = selected.button.dataset.case;
      frame.dataset.scenario = key;
      for (const stage of cases) {
        stage.button.hidden = stage !== selected;
        stage.choice.setAttribute("aria-pressed", String(stage === selected));
      }
      for (const item of frame.querySelectorAll("[data-after]")) item.hidden = key === "wrong";
      const check = stages.find(stage => stage.button.hasAttribute("data-check"));
      check.button.querySelector("small").textContent = key === "wrong" ? "Expected P1 · Found P2" : "Jane Sample · P1";
      select(selected);
    }
    for (const stage of cases) {
      const choice = element("button", labels[stage.button.dataset.case]);
      choice.type = "button";
      choice.addEventListener("click", () => choose(stage));
      stage.choice = choice;
      choices.append(choice);
    }
    choose(cases[0]);
  }

  function bindDemo(link) {
    const button = element("button", link.textContent, "md-button");
    button.type = "button";
    const demo = element("img");
    demo.alt = "An openIMIS eligibility check passes for an eligible policy and stops for an expired one.";
    demo.hidden = true;
    button.addEventListener("click", () => {
      demo.hidden = !demo.hidden;
      if (demo.hidden) demo.removeAttribute("src");
      else demo.src = link.href;
      button.textContent = demo.hidden ? link.textContent : "Stop demo";
    });
    link.replaceWith(button, demo);
  }

  function bind() {
    document.querySelectorAll(".oa-diagram-frame").forEach(bindDiagram);
    document.querySelectorAll("a.oa-play").forEach(bindDemo);
  }
  if (typeof document$ !== "undefined") document$.subscribe(bind);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind);
  else bind();
})();
