import {
  IconBriefcase,
  IconCheck,
  IconCompass,
  IconDots,
  IconGitPullRequest,
  IconLayoutGrid,
  IconLayoutSidebarLeftCollapse,
  IconLogout,
  IconMessageReport,
  IconPlug,
  IconPlus,
  IconSoup,
  IconUsers,
  IconX,
} from '@tabler/icons-react'
import type { ReactNode } from 'react'
import { Bar, Chart, Stage, Text, Window, type Act } from '../../kit'
import './tamari-hero.css'

// Tamari's shell, for the README. Two people: Mia, a member, in her coding
// agent's terminal, and Ana, an admin, in the app (a Compose install).
// Beats: Mia asks her agent for a view; the agent changes her draft copy of
// Sales over MCP and sends it as a proposal; Ana's sidebar counts it; she
// opens Proposals, reads the changes as text, approves, and the change is
// live. Ana goes back to Sales, which is where the loop began.
//
// Real strings: the tool names and their answers (app/server/mcp-space-tools.ts,
// shortened where "…" shows), the Proposals page and its toast
// (app/client/pages/ProposalsPage.tsx). The diff's file and the widget tiles
// are examples. Icons are Tabler, as in the app.

type S = {
  term: boolean
  ask: string
  lines: number
  badge: boolean
  page: 'sales' | 'proposals'
  changes: boolean
  status: 'open' | 'building' | 'approved'
  toast: boolean
}

const initial: S = { term: false, ask: '', lines: 0, badge: false, page: 'sales', changes: false, status: 'open', toast: false }
const poster: S = { ...initial, badge: true, page: 'proposals', changes: true }

const I = { size: 16, stroke: 1.75 }
const ASK = 'Add a renewals view to the Sales space'

async function script(a: Act<S>) {
  await a.wait(700)

  // 1. Mia asks her agent
  a.mark('ask')
  await a.set({ term: true })
  await a.wait(600)
  await a.type('ask', ASK, { interval: 38 })
  await a.wait(500)

  // 2. The agent changes her draft copy, then sends it
  a.mark('agent')
  for (const lines of [1, 2, 3, 4]) {
    await a.set({ lines })
    await a.wait(lines % 2 ? 900 : 1100)
  }
  await a.wait(900)

  // 3. Ana's sidebar counts the proposal
  a.mark('badge')
  await a.set({ term: false, badge: true })
  await a.wait(900)
  await a.click({ at: 'nav-proposals', x: 0.4, y: 0.5 })
  await a.set({ page: 'proposals' })
  await a.wait(1300)

  // 4. She reads the changes as text
  a.mark('read')
  await a.click({ at: 'show', x: 0.5, y: 0.55 })
  await a.set({ changes: true })
  await a.wait(2200)

  // 5. Approve: one build, then it is live
  a.mark('approve')
  await a.click({ at: 'approve', x: 0.5, y: 0.55 })
  await a.set({ status: 'building' })
  await a.wait(1100)
  await a.set({ status: 'approved', changes: false, badge: false, toast: true })
  await a.move({ at: 'rest', x: 0.5, y: 0.5 })
  await a.wait(2400)

  // 6. Back to Sales, where the loop began
  await a.set({ toast: false })
  await a.click({ at: 'nav-sales', x: 0.4, y: 0.5 })
  await a.set({ page: 'sales' })
  await a.wait(400)
  await a.snap({ status: 'open', ask: '', lines: 0 })
  await a.move({ at: 'rest', x: 0.5, y: 0.5 })
  await a.wait(500)
}

function NavRow({ icon, label, active, target, badge }: { icon: ReactNode; label: string; active?: boolean; target?: string; badge?: boolean }) {
  return (
    <div className="mh-nav" data-active={active || undefined} data-target={target}>
      {icon}
      <Text className="mh-nav__label">{label}</Text>
      <span className="mh-nav__badge" data-show={badge || undefined}>
        1
      </span>
    </div>
  )
}

function Sidebar({ s }: { s: S }) {
  return (
    <aside className="mh-side">
      <div className="mh-brand">
        <span className="mh-brand__name">Tamari</span>
        <IconLayoutSidebarLeftCollapse size={18} stroke={1.75} className="mh-icon" />
      </div>
      <nav className="mh-spaces">
        <NavRow icon={<IconSoup {...I} />} label="Tamari" />
        <NavRow icon={<IconBriefcase {...I} />} label="Sales" active={s.page === 'sales'} target="nav-sales" />
      </nav>
      <div className="mh-foot">
        <NavRow icon={<IconPlug {...I} />} label="Connectors" />
        <NavRow icon={<IconUsers {...I} />} label="People & access" />
        <NavRow icon={<IconGitPullRequest {...I} />} label="Proposals" active={s.page === 'proposals'} target="nav-proposals" badge={s.badge} />
        <div className="mh-rule" />
        <NavRow icon={<IconCompass {...I} />} label="Take the tour" />
        <NavRow icon={<IconMessageReport {...I} />} label="Feedback" />
        <div className="mh-me">
          <span className="mh-me__avatar">A</span>
          <Text className="mh-me__mail">ana@northwind.co</Text>
          <IconLogout {...I} className="mh-icon" />
        </div>
      </div>
    </aside>
  )
}

function Tab({ icon, label, active }: { icon: ReactNode; label: string; active: boolean }) {
  return (
    <div className="mh-tab" data-active={active || undefined}>
      <span aria-hidden className="mh-tab__edge" />
      <span className="mh-tab__body">
        {icon}
        <span>{label}</span>
      </span>
      <span className="mh-tab__dots">
        <IconDots size={12} stroke={1.75} />
      </span>
    </div>
  )
}

function Widgets() {
  return (
    <div className="mh-grid">
      <div className="mh-tile">
        <Text className="mh-tile__title">Open deals</Text>
        <div className="mh-big">38</div>
        <div className="mh-delta">+4 this week</div>
      </div>
      <div className="mh-tile mh-tile--wide">
        <Text className="mh-tile__title">Pipeline</Text>
        <Chart kind="bars" data={[4, 6, 5, 9, 7, 11, 8, 12, 10, 14, 9, 13]} width={380} height={86} className="mh-chart" />
      </div>
      <div className="mh-tile mh-tile--wide">
        <Text className="mh-tile__title">Recent deals</Text>
        {[150, 118, 172].map((w, i) => (
          <div className="mh-line" key={i}>
            <IconBriefcase size={14} stroke={1.75} className="mh-icon-faint" />
            <Bar w={w} h={6} tone={3} />
            <span className="mh-line__spacer" />
            <Bar w={34} h={5} tone={2} />
          </div>
        ))}
      </div>
    </div>
  )
}

const DIFF = `diff --git a/sales/.tamari/views/renewals.tsx b/sales/.tamari/views/renewals.tsx
new file mode 100644
--- /dev/null
+++ b/sales/.tamari/views/renewals.tsx
@@ -0,0 +1,31 @@
+import { Empty, Page } from '../ui/kit'
+import { useRenewals } from '../lib/renewals'
+
+export const config = { title: 'Renewals', icon: 'refresh' }`

function Proposals({ s }: { s: S }) {
  const open = s.status !== 'approved'
  return (
    <div className="mh-props">
      <div className="mh-props__head">
        <span className="mh-props__title">Proposals</span>
        <span className="mh-props__sub">
          Changes members made to spaces, and spaces they want to share, from their coding agent. Approve one to put it live; nothing changes until you do.
        </span>
      </div>
      <div className="mh-props__label">Waiting</div>
      <div className="mh-props__none" data-show={!open || undefined}>
        Nothing waits for you. When a member changes a space with their coding agent and sends it, it shows up here.
      </div>
      <div className="mh-props__label" data-show={!open || undefined} data-fade>
        Decided
      </div>
      <div className="mh-row" data-decided={!open || undefined}>
        <div className="mh-row__top">
          <div className="mh-row__text">
            <span className="mh-row__summary">Add a renewals view</span>
            <span className="mh-row__meta">Change to Sales · mia@northwind.co · Just now</span>
          </div>
          <span className="mh-badge" data-tone={open ? 'secondary' : 'outline'}>
            {open ? 'Waiting' : 'Approved'}
          </span>
        </div>
        <div className="mh-row__more" data-show={open || undefined}>
          <div className="mh-row__actions">
            <span className="mh-btn mh-btn--outline" data-target="show">
              {s.changes ? 'Hide the changes' : 'Show the changes'}
            </span>
            <span className="mh-btn mh-btn--primary" data-target="approve" data-busy={s.status === 'building' || undefined}>
              {s.status === 'building' ? 'Building…' : 'Approve'}
            </span>
            <span className="mh-btn">Reject</span>
          </div>
          <pre className="mh-diff" data-show={s.changes || undefined}>
            {DIFF}
          </pre>
        </div>
      </div>
    </div>
  )
}

// The agent's four lines: two tool calls and what Tamari answered.
const CALLS: [string, string][] = [
  ['change_space_files', 'The change is in your own draft copy of sales … only you see it.'],
  ['submit_proposal', 'status: sent. An admin approves or rejects it on the Proposals page of the app.'],
]

function Terminal({ s }: { s: S }) {
  return (
    <div className="mh-term" data-show={s.term || undefined}>
      <div className="mh-term__bar">
        <span className="mh-term__dot" />
        <span className="mh-term__dot" />
        <span className="mh-term__dot" />
        <span className="mh-term__title">Mia, a member, in her coding agent</span>
      </div>
      <div className="mh-term__body">
        <div className="mh-term__ask">
          <span className="mh-term__prompt">&gt;</span>
          <span>{s.ask}</span>
          <span className="mh-term__caret" data-show={s.lines === 0 || undefined} />
        </div>
        {CALLS.map(([tool, answer], i) => (
          <div className="mh-term__call" key={tool}>
            <div className="mh-term__line" data-show={s.lines > i * 2 || undefined}>
              <span className="mh-term__bullet">●</span>
              <span>
                tamari · <b>{tool}</b> <span className="mh-term__dim">(MCP)</span>
              </span>
            </div>
            <div className="mh-term__line mh-term__line--answer" data-show={s.lines > i * 2 + 1 || undefined}>
              <span className="mh-term__dim">⎿</span>
              <span>{answer}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default function TamariHero() {
  return (
    <Stage width={960} height={540} initial={initial} poster={poster} script={script} cursor={{ at: { at: 'rest', x: 0.5, y: 0.5 } }} className="mh-stage">
      {(s) => (
        <>
          <Window url={`localhost:13390/${s.page}`} urlShape="pill" className="mh-window" body={{ className: 'mh-body' }}>
            <div className="mh-app">
              <Sidebar s={s} />
              <div className="mh-main">
                <header className="mh-header">
                  <div className="mh-tabs" data-show={s.page === 'sales' || undefined}>
                    <Tab icon={<IconLayoutGrid {...I} />} label="Widgets" active />
                    <Tab icon={<IconBriefcase {...I} />} label="Deals" active={false} />
                    <div className="mh-plus">
                      <IconPlus {...I} />
                    </div>
                  </div>
                </header>
                <main className="mh-sheet">
                  <div className="mh-pane" data-show={s.page === 'sales' || undefined}>
                    <Widgets />
                  </div>
                  <div className="mh-pane" data-show={s.page === 'proposals' || undefined}>
                    <Proposals s={s} />
                  </div>
                  <span className="mh-rest" data-target="rest" />
                  <div className="mh-toast" data-show={s.toast || undefined}>
                    <IconCheck {...I} className="mh-toast__ok" />
                    <span>Change to Sales is live.</span>
                    <IconX size={14} stroke={1.75} className="mh-icon" />
                  </div>
                </main>
              </div>
            </div>
          </Window>
          <Terminal s={s} />
        </>
      )}
    </Stage>
  )
}
