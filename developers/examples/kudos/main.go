//go:build wasip1

// kudos: a wiki block that keeps data of its own (wiki_pages.macro_action)
// and gives search its text (wiki_pages.macro_render).
package main

import (
	"encoding/json"
	"fmt"
	"strings"

	"vectored.dev/plugin-sdk/go/guest"
)

func init() {
	guest.Serve("wiki_pages.macro_action", action)
	guest.Serve("wiki_pages.macro_render", func(c guest.ServiceCall) guest.ServiceResult {
		var in struct {
			Params params `json:"params"`
		}
		_ = json.Unmarshal(c.Input, &in) // unreadable parameters: the default text
		return guest.Answer(map[string]string{"text": in.Params.text()})
	})
}

// params are the block's settings; the Wiki fits them to the manifest's
// schema before the plugin sees them.
type params struct {
	Label string `json:"label"`
}

func (p params) text() string {
	if l := strings.TrimSpace(p.Label); l != "" {
		return "Kudos: " + l
	}
	return "Kudos"
}

// state is what every action answers: the count, and whether the person
// asking gave kudos. Counts only: it never names anyone.
type state struct {
	Count int64 `json:"count"`
	Mine  bool  `json:"mine"`
}

func action(c guest.ServiceCall) guest.ServiceResult {
	var in struct {
		Action string `json:"action"`
		Block  string `json:"block"`
		Page   string `json:"page"`
		Viewer struct {
			ID      int64 `json:"id"`
			CanEdit bool  `json:"canEdit"`
		} `json:"viewer"`
	}
	if err := json.Unmarshal(c.Input, &in); err != nil || in.Block == "" || in.Page == "" {
		return guest.ServiceError("unreadable call")
	}
	// The Wiki already checked the action is declared, that write actions
	// came from a click, and that editor actions come from an editor.
	notify := false
	switch in.Action {
	case "get":
	case "toggle":
		n, err := guest.DBExec("DELETE FROM kudos WHERE page = $1 AND block = $2 AND user_id = $3", in.Page, in.Block, in.Viewer.ID)
		if err != nil {
			return guest.ServiceError(err.Error())
		}
		if n == 0 {
			// ON CONFLICT: a double click from two tabs counts once.
			if _, err := guest.DBExec("INSERT INTO kudos (page, block, user_id) VALUES ($1, $2, $3) ON CONFLICT DO NOTHING", in.Page, in.Block, in.Viewer.ID); err != nil {
				return guest.ServiceError(err.Error())
			}
		}
		notify = true
	case "reset":
		if _, err := guest.DBExec("DELETE FROM kudos WHERE page = $1 AND block = $2", in.Page, in.Block); err != nil {
			return guest.ServiceError(err.Error())
		}
		notify = true
	default:
		return guest.ServiceError(fmt.Sprintf("unknown action %q", in.Action))
	}
	s, err := read(in.Page, in.Block, in.Viewer.ID)
	if err != nil {
		return guest.ServiceError(err.Error())
	}
	// notify: other readers of the page read the block again.
	return guest.Answer(map[string]any{"result": s, "notify": notify})
}

func read(page, block string, viewer int64) (state, error) {
	rows, err := guest.DBQuery("SELECT COUNT(*), COUNT(*) FILTER (WHERE user_id = $3) FROM kudos WHERE page = $1 AND block = $2", page, block, viewer)
	if err != nil || len(rows.Rows) == 0 {
		return state{}, err
	}
	return state{Count: toInt(rows.Rows[0][0]), Mine: toInt(rows.Rows[0][1]) > 0}, nil
}

// toInt reads a number the host sent as JSON (a float64 or a string).
func toInt(v any) int64 {
	switch n := v.(type) {
	case float64:
		return int64(n)
	case string:
		var i int64
		_, _ = fmt.Sscan(n, &i)
		return i
	}
	return 0
}

func main() {}
