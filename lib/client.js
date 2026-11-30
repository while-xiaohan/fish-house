;(() => {
  // 大肥鱼的小屋 · DSH 客户端半侧
  //
  // 两个入口：
  //  1) DSH 右侧栏（用户口中的「任务栏」）的「大肥鱼的小屋」标签页；
  //  2) 设置 →「大肥鱼的小屋」分区。
  //
  // 面板用 iframe 直嵌。实测 DSH 页面本身没有 CSP，8899 也不发
  // X-Frame-Options，iframe 能正常显示；webview 在桌面版里没有 attach，
  // 会是一片黑，所以这里不用 webview。
  const PANEL_URL = "http://127.0.0.1:8899/panel/";

  // dsh-pet 头像（去白底、64px，内联避免插件包路径/CSP 问题）
  const PET_NAV_ICON = "data:image/png;base64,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";

  function makeFactory() {
    return (require) => {
      const React = require("react");
      const h = React.createElement;
      const name = "fish-house-panel";
      const inject = ["slots", "sidebarRight", "betterSidebar"];
      const TAB_KIND = "dsh-fish-house:panel";

      let ctxRef = null;

      function rightSidebar() {
        return ctxRef && ctxRef.sidebarRight;
      }

      function openCustomTab() {
        const right = rightSidebar();
        if (!right || typeof right.openTab !== "function") return false;
        try {
          right.openTab(TAB_KIND, { params: {} });
          return true;
        } catch (err) {
          return false;
        }
      }

      function openBrowserTab() {
        const right = rightSidebar();
        if (right && typeof right.openTab === "function") {
          try {
            right.openTab("browser", { params: { url: PANEL_URL } });
            return true;
          } catch (err) {
            console.warn("[dsh-fish-house] 右侧栏 Browser 打不开：", err);
          }
        }
        return false;
      }

      function openExternal() {
        window.open(PANEL_URL, "_blank", "noopener");
      }

      const buttonStyle = {
        fontSize: 12,
        padding: "3px 9px",
        borderRadius: 6,
        border: "1px solid rgba(128,128,128,.35)",
        background: "transparent",
        color: "inherit",
        cursor: "pointer",
        flex: "none",
      };

      // —— iframe 面板：右侧栏标签页和设置分区共用 ——
      function Panel(props) {
        const height = (props && props.height) || "100%";
        const minHeight = props && props.minHeight != null ? props.minHeight : 360;
        const [frameKey, setFrameKey] = React.useState(0);

        return h(
          "div",
          {
            style: {
              display: "flex",
              flexDirection: "column",
              height,
              minHeight,
              background: "#111",
              overflow: "hidden",
            },
          },
          h(
            "div",
            {
              style: {
                display: "flex",
                alignItems: "center",
                gap: 8,
                padding: "6px 10px",
                borderBottom: "1px solid rgba(128,128,128,.25)",
                flex: "none",
                color: "#ddd",
              },
            },
            h(
              "span",
              {
                style: {
                  fontSize: 12,
                  opacity: 0.75,
                  flex: 1,
                  overflow: "hidden",
                  textOverflow: "ellipsis",
                  whiteSpace: "nowrap",
                },
              },
              PANEL_URL
            ),
            h(
              "button",
              {
                type: "button",
                title: "重新加载面板",
                style: buttonStyle,
                onClick: () => setFrameKey((k) => k + 1),
              },
              "刷新"
            ),
            h(
              "button",
              {
                type: "button",
                title: "在右侧栏 Browser 标签打开",
                style: buttonStyle,
                onClick: openBrowserTab,
              },
              "Browser 打开"
            ),
            h(
              "button",
              {
                type: "button",
                title: "用系统浏览器打开",
                style: buttonStyle,
                onClick: openExternal,
              },
              "浏览器打开"
            )
          ),
          h("iframe", {
            key: frameKey,
            src: PANEL_URL,
            title: "大肥鱼的小屋管理面板",
            allow: "autoplay; clipboard-read; clipboard-write",
            style: {
              border: 0,
              flex: 1,
              width: "100%",
              minHeight: 320,
              display: "block",
              background: "#111",
            },
          })
        );
      }

      function TabPanel() {
        return h(Panel, { height: "100%" });
      }

      function SettingsPanel() {
        // 高度跟随设置窗口，窗口变小时一起收缩，避免 iframe 撑出弹窗边界。
        return h(Panel, {
          height: "min(560px, calc(100vh - 180px))",
          minHeight: 0,
        });
      }

      function PetNavIcon({ size = 16 } = {}) {
        const px = Number(size) || 16;
        return h("img", {
          src: PET_NAV_ICON,
          width: px,
          height: px,
          alt: "",
          "aria-hidden": true,
          draggable: false,
          style: {
            width: px + "px",
            height: px + "px",
            objectFit: "contain",
            display: "block",
          },
        });
      }

      // DSH 首页左侧「新会话」按钮在窄侧栏下是固定宽度的，会横向伸到主内容区。
      // 这是 DSH 主界面的布局修正，和鱼屋面板本身无关；用 DOM 几何测量做兜底，
      // 不改 DSH 的 asar，也不依赖某个容易变化的 class 名。
      function installNewChatWidthFix() {
        if (typeof document === "undefined" || typeof window === "undefined") return () => {};
        const observeRoot = document.body || document.documentElement;
        if (!observeRoot) return () => {};
        let scheduled = false;
        let stopped = false;

        const findButton = () => {
          const nodes = document.querySelectorAll('button, [role="button"], a, [tabindex], div, span');
          let best = null;
          for (const node of nodes) {
            const text = (node.innerText || node.textContent || "").replace(/\s+/g, "");
            if (!text.includes("新会话") && !text.includes("新建会话") && !text.includes("新对话")) continue;
            const rect = node.getBoundingClientRect();
            if (rect.width < 80 || rect.height < 24 || rect.height > 70) continue;
            if (rect.top > window.innerHeight * 0.3) continue;
            if (!best || rect.top < best.rect.top || (rect.top === best.rect.top && rect.width < best.rect.width)) best = { node, rect };
          }
          return best;
        };

        const fit = () => {
          scheduled = false;
          if (stopped) return;
          const hit = findButton();
          if (!hit) return;
          const { node, rect } = hit;

          // 往上找真正的左侧栏容器：宽度在 180~320、贴左边、不是整页。
          let root = node.parentElement;
          let sidebar = null;
          while (root && root !== document.body) {
            const r = root.getBoundingClientRect();
            if (r.width >= 180 && r.width <= 320 && r.left <= 8 && r.right < window.innerWidth * 0.6) {
              sidebar = root;
              break;
            }
            root = root.parentElement;
          }
          if (!sidebar) return;
          const rootRect = sidebar.getBoundingClientRect();
          const target = Math.round(rootRect.width - 32);
          if (target < 80 || target >= rect.width - 1) return;

          node.style.setProperty("width", `${target}px`, "important");
          node.style.setProperty("max-width", `${target}px`, "important");
          node.style.setProperty("min-width", "0px", "important");
          node.style.setProperty("box-sizing", "border-box", "important");
        };

        const schedule = () => {
          if (scheduled || stopped) return;
          scheduled = true;
          if (typeof requestAnimationFrame === "function") requestAnimationFrame(fit);
          else setTimeout(fit, 0);
        };

        const observer = new MutationObserver(schedule);
        observer.observe(observeRoot, {
          subtree: true,
          childList: true,
          attributes: true,
          attributeFilter: ["class", "style", "width"],
        });
        window.addEventListener("resize", schedule);
        schedule();
        setTimeout(schedule, 80);
        setTimeout(schedule, 300);

        return () => {
          stopped = true;
          observer.disconnect();
          window.removeEventListener("resize", schedule);
        };
      }

      function apply(ctx) {
        ctxRef = ctx;

        // DSH 首页「新会话」横向溢出修正（与鱼屋业务无关，只是借插件生命周期挂一下）
        try { installNewChatWidthFix(); }
        catch (err) { console.warn("[dsh-fish-house] 新会话宽度修正启动失败：", err); }

        // 1) 设置页分区
        ctx.slots.inject("settings.section", () =>
          ctx.slots.register(
            {
              name: "settings.section",
              id: "fish-house-panel",
              order: 31,
              label: () => "大肥鱼的小屋",
            },
            SettingsPanel
          )
        );

        // 设置页左侧导航图标：DSH 0.2.2+ 的 settings.section.icon 座位
        try {
          ctx.slots.inject("settings.section.icon", () => {
            let dispose = null;
            try {
              dispose = ctx.slots.register(
                { name: "settings.section.icon", id: "fish-house-panel" },
                PetNavIcon
              );
            } catch (err) {
              console.warn("[dsh-fish-house] 设置页图标注册失败：", err);
              return () => {};
            }
            return () => {
              if (typeof dispose === "function") dispose();
            };
          });
        } catch (err) {
          console.warn("[dsh-fish-house] 当前 DSH 未提供 settings.section.icon 座位：", err);
        }

        // 2) 右侧栏标签页。注册类型后主动打开一次，让它出现在右侧那一列。
        ctx.effect(() => {
          let dispose = null;
          try {
            dispose = ctx.betterSidebar.registerTab({
              id: TAB_KIND,
              title: "大肥鱼的小屋",
              description: "鱼屋面板：主题、动作与视频状态机管理",
              icon: (size) =>
                h(
                  "svg",
                  {
                    viewBox: "0 0 24 24",
                    width: size || 16,
                    height: size || 16,
                    fill: "none",
                    "aria-hidden": true,
                  },
                  h("path", {
                    d: "M3 11.2 12 4.4l9 6.8",
                    stroke: "currentColor",
                    strokeWidth: 1.8,
                    strokeLinecap: "round",
                    strokeLinejoin: "round",
                  }),
                  h("path", {
                    d: "M5.4 11v7.2h13.2V11",
                    stroke: "currentColor",
                    strokeWidth: 1.8,
                    strokeLinecap: "round",
                  }),
                  h("path", {
                    d: "M9.2 15.1c1-1.5 4.6-1.7 6-.3-1.4 1.4-5 1.2-6 .3Z",
                    fill: "currentColor",
                    opacity: 0.9,
                  })
                ),
              single: true,
              component: () => h(TabPanel, {}),
            });
          } catch (err) {
            // HMR 重载时旧注册可能还没释放；类型已存在就直接复用。
            console.warn("[dsh-fish-house] 注册侧边栏标签失败：", err);
          }

          // 只在右侧栏注册这个标签，不再自动打开它：开 DSH 就占掉右半边太吵。
          // 原来这里有「800ms 后 openTab，没成功每 500ms 重试，最多 40 次」的自动弹出逻辑，已去掉；
          // 标签还在右侧那一列里，用户自己点就打开。
          return () => {
            if (typeof dispose === "function") dispose();
          };
        }, "dsh-fish-house: right sidebar tab");
      }

      return { apply, inject, name };
    };
  }

  window.__ModuleLoader__.load({
    id: "dsh-fish-house",
    factory: makeFactory(),
  });
})();
