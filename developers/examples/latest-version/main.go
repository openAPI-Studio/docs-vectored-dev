//go:build wasip1

// latest-version: an MCP tool for AI applications (Depotex).
package main

import (
	"encoding/json"
	"errors"

	"vectored.dev/plugin-sdk/go/guest"
)

type args struct {
	Name   string `json:"name"`
	Format string `json:"format"`
}

// hit is the part of a search result this tool reads.
type hit struct {
	ID         int64  `json:"id"` // the versionId other artifact calls take
	Space      string `json:"space"`
	Repository string `json:"repository"`
	Format     string `json:"format"`
	Name       string `json:"name"`
	Version    string `json:"version"`
	CreatedAt  string `json:"createdAt"`
}

func init() {
	guest.Tool("latest_version", func(c guest.ToolCall) guest.ToolResult {
		var a args
		if err := json.Unmarshal(c.Arguments, &a); err != nil || a.Name == "" {
			return guest.ToolError("Give the package name.") // the AI app sees this
		}
		// Reads as the person calling: only spaces they can open.
		// Status "ok" leaves out quarantined, blocked and broken versions.
		raw, err := guest.SearchArtifacts(guest.ArtifactQuery{Query: a.Name, Format: a.Format, Status: "ok", Limit: 50})
		if err != nil {
			var he *guest.HostError
			if errors.As(err, &he) && he.Code == "rate_limited" {
				return guest.ToolError("Depotex is busy; try again in a moment.")
			}
			return guest.ToolResult{Error: err.Error()} // the plugin's own failure, logged by the host
		}
		var res struct {
			Results []hit `json:"results"`
		}
		if err := json.Unmarshal(raw, &res); err != nil {
			return guest.ToolResult{Error: "unexpected search result"}
		}
		// Results come by relevance: keep the newest exact match.
		var best *hit
		for i, h := range res.Results {
			if h.Name == a.Name && (best == nil || h.CreatedAt > best.CreatedAt) {
				best = &res.Results[i]
			}
		}
		if best == nil {
			return guest.Text("No usable version of " + a.Name + " that you can see.")
		}
		return guest.JSON(best)
	})
}

func main() {}
