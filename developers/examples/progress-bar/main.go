//go:build wasip1

// progress-bar: a wiki block drawn by the plugin (ui/index.html, slot
// content.macro), the text search finds for it (wiki_pages.macro_render),
// and the conversion of imported macros (wiki_imports.macro).
package main

import (
	"encoding/json"
	"fmt"
	"strconv"
	"strings"
	"unicode/utf8"

	"vectored.dev/plugin-sdk/go/guest"
)

// params are the block's parameters, as the frame stores them.
type params struct {
	Label   string  `json:"label"`
	Percent float64 `json:"percent"`
}

func init() {
	// Search text: called when a page with the block is published.
	guest.Serve("wiki_pages.macro_render", func(c guest.ServiceCall) guest.ServiceResult {
		var in struct {
			Slot   string `json:"slot"`
			Params params `json:"params"`
		}
		// Parameters are whatever a page's writers stored: anything this
		// plugin can't read gets no text (an error would count against it).
		if err := json.Unmarshal(c.Input, &in); err != nil || in.Slot != "bar" {
			return guest.Answer(map[string]string{"text": ""})
		}
		return guest.Answer(map[string]string{"text": text(in.Params)})
	})

	// Imports: called for each macro the import doesn't convert itself.
	guest.Serve("wiki_imports.macro", func(c guest.ServiceCall) guest.ServiceResult {
		var in struct {
			Name   string            `json:"name"`
			Params map[string]string `json:"params"`
			Body   string            `json:"body"`
		}
		if err := json.Unmarshal(c.Input, &in); err != nil || in.Name != "progress" {
			return guest.Answer(map[string]string{}) // not ours: empty answer
		}
		pct, _ := strconv.ParseFloat(strings.TrimSuffix(in.Params["percentage"], "%"), 64)
		p := params{Label: in.Params["title"], Percent: pct}
		return guest.Answer(map[string]any{"slot": "bar", "params": p, "text": text(p)})
	})
}

// text is what search finds for a bar, and what readers without the
// frame see: its label and percentage.
func text(p params) string {
	label := strings.Join(strings.Fields(p.Label), " ")
	if utf8.RuneCountInString(label) > 200 {
		label = string([]rune(label)[:200])
	}
	pct := min(max(int(p.Percent+0.5), 0), 100)
	if label == "" {
		return fmt.Sprintf("%d%%", pct)
	}
	return fmt.Sprintf("%s %d%%", label, pct)
}

func main() {}
