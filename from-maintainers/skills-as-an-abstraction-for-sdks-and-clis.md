---
title: "Skills as an Abstraction for SDKs and CLIs"
author: "Jarkko Moilanen"
date: 2026-12-13
description: "How skills can guide assistants through data product workflows using SDKs, CLIs, MCP, and plugins."
---

Think about planning a business trip. A travel adviser uses systems to find flights and hotels, but access to those systems is only part of the work. The adviser also needs to understand your destination, schedule, preferences, and which choices you want to review before making a booking.

A coding assistant works in a similar way. It receives an objective, selects tools, and interprets their results. An SDK and its interfaces provide the operations, while a skill gives the assistant guidance for combining those operations into a workflow. The assistant also needs to know what information to look for, how the capabilities fit together, and where your review belongs.

For the Open Data Products SDK, you might ask the assistant to turn a business brief into a data product proposal. A skill would guide it through the work, while the SDK performs operations such as generating and validating the draft. You review the result and decide what happens next.

We are exploring this approach for version 1.0 of the Open Data Products SDK. The SDK already offers a Python interface, a CLI, and an MCP server. We are planning to add skills that guide assistants through data product workflows. This has led us to reconsider how these components relate and which interfaces are needed for different users and environments.

## From operations to workflows

The Open Data Products SDK supports work across the data product lifecycle. You use it to validate specifications, explore catalogs and graphs, work with data contracts, generate drafts, and connect data product work to other platforms.

Each operation solves part of a task. A user's request often spans several of them. Consider a business brief that needs to become a data product proposal. The assistant needs to inspect the source, identify the business purpose, prepare a product draft, validate it against the relevant specification, and present missing information for review. Depending on the workflow, the next step might involve preparing delivery artifacts or publishing a reviewed draft to a platform.

A command tells the assistant what operation is available. A skill gives it guidance for the wider task. It describes what to examine, how to use the available operations, how to interpret their results, and what to communicate to the user. [OpenAI describes skills](https://developers.openai.com/plugins/concepts/skills) as folders containing instructions and resources for repeatable workflows.

This is where I see a parallel with SDKs. SDKs make underlying capabilities easier for developers to apply. Skills make those capabilities easier for assistants to apply to a user's objective. The distinction remains important: an SDK contains executable code, while a skill provides instructions. The assistant follows those instructions and invokes the tools that perform the work.

## The CLI as an execution route

A coding assistant with terminal access already has a route to the Open Data Products SDK. It runs CLI commands, reads their output, and decides what to do next. A skill supplies guidance for choosing and combining those commands.

For a data product review, the skill might guide the assistant to inspect the document first, identify its specification version, run validation, and separate technical errors from missing business context. The assistant then explains the findings in terms the user understands. The SDK performs the validation, while the assistant uses the result to support the review.

This arrangement has a practical advantage. The same CLI serves developers, scripts, CI pipelines, and coding assistants. We still need to design commands and output formats that work well for assistants, but we do not need a separate execution mechanism for every audience.

The skill also needs to be maintained alongside the commands it describes. If a command changes and its skill does not, the assistant receives outdated guidance. The SDK version and the skill version therefore need to stay aligned.

## Where MCP fits

The Model Context Protocol gives compatible assistants another route to tools and context. An MCP server exposes operations through a structured interface, and the assistant calls the available tools through that server.

The Open Data Products SDK already has an MCP server. Its documented tools support tasks such as validation, explanation, vocabulary search, graph traversal, and data contract alignment. The [published documentation](https://opendataproducts.org/sdk/docs/agents.html) directs users to the CLI or Python API for artifact-writing workflows, so interface coverage remains an important part of choosing the route.

Skills over MCP adds another dimension. [Anthropic announced the feature](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) in November 2026, allowing MCP servers to provide skills alongside their tools. The server supplies both operations and guidance to a compatible client.

That is useful for assistants that connect through MCP, especially when the server is how an organization distributes access to a service. It does not make MCP a requirement for a coding assistant that already has the SDK, the relevant skill, and access to the CLI. In that environment, CLI and MCP are alternative routes to SDK capabilities, with different interfaces and potentially different coverage.

## Bringing skills with SDK plugins

We are also exploring professional plugins for the Open Data Products SDK. These plugins would add capabilities for platforms and delivery environments such as OpenMetadata, Databricks, Jira, and GitHub.

The installation model we are considering is straightforward. A user installs a plugin, and the installation makes its skills available to supported coding assistants. The plugin supplies the platform-specific operations. The skills explain how to apply those operations in the context of data product work.

For example, an OpenMetadata plugin could include guidance for inspecting an existing ODPS product, checking whether the information is ready for review, and preparing a supported operation in OpenMetadata. The assistant would use the plugin's commands and present the outcome to the user. An external write would remain subject to the controls provided by the integration and the user's environment.

This is a proposed direction for v1.0. We still need to verify skill installation and discovery for each supported assistant, align skill updates with plugin versions, and test the workflows against real inputs. Those details determine whether the installation experience works as intended.

## A new responsibility for SDK authors

SDKs have traditionally given developers access to capabilities and documentation explaining how to use them. Skills add an opportunity to package workflow guidance in a form that an assistant uses while working on a task.

That guidance needs the same care as the software around it. A skill should reflect the actual commands available in the installed version. It should help the assistant distinguish source facts from generated proposals, handle errors, and identify decisions that require review. The SDK and its integrations still need to enforce validation, permissions, and write controls. Instructions alone do not guarantee correct behavior.

For the Open Data Products SDK, this changes how we think about a plugin. A plugin provides capabilities for a platform. Its skills explain how an assistant should apply those capabilities to data product work. The user starts with an objective, and the assistant has a guided route through the operations needed to produce a reviewable result.

We will continue to support different ways of accessing the SDK. The design decision is to use the route that fits the environment, and to provide the guidance that makes those capabilities useful for the work people need to complete.
