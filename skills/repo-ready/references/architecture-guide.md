# Architecture diagram guide

Use a Mermaid diagram to explain how a user action moves through the actual code. Read entry points, imports, package boundaries, and data flow before selecting a template. Replace every example node with a verified folder, module, service, or external dependency. Remove parts that the project does not have.

## CLI tool

```mermaid
flowchart LR
    User[User] --> CLI[CLI entry point]
    CLI --> Args[Argument parser]
    Args --> Core[Core module]
    Core --> Input[Input adapter]
    Core --> Output[Output adapter]
```

## Web app and API

```mermaid
flowchart LR
    Browser[Browser] --> Web[Web client]
    Web --> API[API routes]
    API --> Service[Service layer]
    Service --> Store[(Database)]
    Service --> External[External service]
```

## Library or SDK

```mermaid
flowchart LR
    App[Calling application] --> Public[Public API]
    Public --> Client[Client module]
    Client --> Transport[Transport adapter]
    Transport --> Remote[Remote API]
    Client --> Types[Shared types]
```

## Monorepo

```mermaid
flowchart LR
    App[apps/web] --> Shared[packages/shared]
    App --> API[apps/api]
    API --> Shared
    API --> Store[(Database)]
    Tools[tools/build] --> Shared
```

## Readability and accuracy

- Keep diagrams under 12 nodes; group internal details when needed.
- Use real directory and module names in node labels, such as `src/cli` or `packages/client`.
- Label important edges with a verb or data type only when it clarifies the flow.
- Keep direction consistent: user or caller on the left, dependencies or outputs on the right.
- Include external systems only when the code actually communicates with them.
- Avoid styling for decoration. Use Mermaid syntax supported by common GitHub renderers.
- Check that each arrow represents a real call, dependency, or data transfer.
