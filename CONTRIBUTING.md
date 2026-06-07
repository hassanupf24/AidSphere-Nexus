# Contributing to AidSphere Nexus

First off, thank you for considering contributing to AidSphere Nexus. It's people like you that make AidSphere Nexus such a great tool for the humanitarian community.

## Where do I go from here?

If you've noticed a bug or have a feature request, make one! It's generally best if you get confirmation of your bug or approval for your feature request this way before starting to code.

## Fork & create a branch

If this is something you think you can fix, then fork AidSphere Nexus and create a branch with a descriptive name.

A good branch name would be (where issue #325 is the ticket you're working on):

```sh
git checkout -b 325-fix-vulnerability-scoring
```

## Implementation Guidelines

1. **Test Driven**: Please write tests for any new agent logic. Run `pytest` locally.
2. **Typescript Strictness**: Frontend code must pass `tsc -b` without any `any` typing overrides where avoidable.
3. **Keep ML Models Light**: Avoid introducing massive PyTorch/Tensorflow binaries unless explicitly discussed in an architecture review. We aim to keep deployment light for low-resource environments.

## Pull Request Process

1. Ensure any install or build dependencies are removed before the end of the layer when doing a build.
2. Update the README.md with details of changes to the interface, this includes new environment variables, exposed ports, useful file locations and container parameters.
3. You may merge the Pull Request in once you have the sign-off of two other developers, or if you do not have permission to do that, you may request the second reviewer to merge it for you.
