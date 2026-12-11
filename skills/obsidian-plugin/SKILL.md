---
name: obsidian-plugin
description: Build, debug, or release Obsidian plugins using TypeScript and the Obsidian API.
---

# Obsidian plugins

For existing projects, follow the repository's entrypoint, package manager, build scripts and supported app versions. Check API signatures against the installed `obsidian` types or the [API declarations](https://github.com/obsidianmd/obsidian-api/blob/master/obsidian.d.ts).

For a new plugin, start from the [sample plugin](https://github.com/obsidianmd/obsidian-sample-plugin) for the build configuration and manifest. Set a unique lowercase hyphenated ID, name, version, minimum compatible app version, description, author and desktop compatibility. Keep Node and Electron dependencies out of mobile paths. Mark desktop-only plugins with `isDesktopOnly: true`.

## Lifecycle and data

- Export a default subclass of `Plugin`. In `onload`, merge saved settings over defaults before registering dependent commands or views. Use `this.loadData()` and `this.saveData(settings)`. Clear the settings tab container before rebuilding its controls in `display()`.
- Wrap workspace and vault subscriptions in `this.registerEvent(...)`. Use `registerDomEvent` and `registerInterval` for DOM listeners and timers. Release remaining resources on unload.
- Use `editorCallback` for commands that need an editor. For a selection edit, use `editor.getSelection()` and `editor.replaceSelection(...)`.
- Guard a missing active file before reading it or calling `this.app.metadataCache.getFileCache(file)`. The cache can also be empty. Prefer cached metadata for repeated lookups. For read-modify-write edits use `vault.process` with a synchronous transform.
- Use `addRibbonIcon` for shortcuts, `Notice` for brief feedback, and `Modal` or `FuzzySuggestModal` for input. Clear modal content on close.

## Conditional commands

A palette check must have no side effects. Recheck availability on invocation and return false if the condition has changed.

```typescript
this.addCommand({
    id: 'conditional-command',
    name: 'Run action',
    checkCallback: (checking) => {
        if (!this.someCondition()) return false;
        if (!checking) this.runAction();
        return true;
    }
});
```

## Sidebar views

Register the `ItemView` factory with `this.registerView(VIEW_TYPE, leaf => new MyView(leaf))` during load. Use the same type in `getViewType()`. In an async action, handle a missing leaf and await the view change before revealing it. If a conditional command needs this leaf, acquire it after the palette check and return false from the callback if it is missing. Handle promise rejections when starting async work from the synchronous callback.

```typescript
const workspace = this.app.workspace;
const leaf = workspace.getRightLeaf(false);
if (!leaf) return;
await leaf.setViewState({ type: VIEW_TYPE, active: true });
await workspace.revealLeaf(leaf);
```

## Verify and release

Run the project's type check and production build. For the sample workflow use `npm install`, `npm run dev` for watch mode and `npm run build` for production.

For a local test, place `manifest.json`, compiled `main.js` and optional `styles.css` in the test vault's `.obsidian/plugins/<id>/`. Enable or reload the plugin and exercise the changed behavior. Disable and re-enable to check for duplicate handlers. If changes are missing, check the deployed bundle, manifest ID, app compatibility and developer console. Distinguish build results from tests in Obsidian.

For release preparation, sync the version in the manifest and package metadata and map the release to its minimum app version in `versions.json`. For an authorized GitHub release, tag the exact version without a leading `v` and attach the same runtime files used for testing.

Community submission is separate. Check the README and [plugin guidelines](https://docs.obsidian.md/Plugins/Releasing/Plugin+guidelines). For a requested submission, add the ID, name, author, description and owner/repository to `community-plugins.json` in an [obsidian-releases](https://github.com/obsidianmd/obsidian-releases) pull request.
