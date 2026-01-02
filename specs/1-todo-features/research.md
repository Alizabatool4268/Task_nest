# Research: Intermediate Features Upgrade Todo Application

**Feature**: 1-todo-features
**Date**: 2026-01-01
**Status**: Complete

## Overview

Research for implementing priorities, tags, search, filtering, and sorting features in the existing in-memory Todo application.

## Decision: Priority Representation
**Rationale**: Using string literals "high", "medium", "low" for priority values is intuitive and matches the specification requirements. This approach allows for easy comparison and sorting while maintaining readability.
**Alternatives considered**:
- Integer values (1, 2, 3) - less readable
- Enum classes - more complex than needed for this use case
- Single characters ('H', 'M', 'L') - less descriptive

## Decision: Tags Storage
**Rationale**: Storing tags as a list of strings `[str]` provides flexibility for multiple tags per task while maintaining simplicity. This structure allows for easy searching and filtering operations.
**Alternatives considered**:
- Comma-separated string - harder to parse and manipulate
- Set data structure - might lose order, unnecessary complexity
- Dictionary/object - overkill for simple tag storage

## Decision: Search Implementation
**Rationale**: Keyword matching across title, description, and tags using substring matching provides a simple and effective search functionality. Case-insensitive matching improves user experience.
**Alternatives considered**:
- Regular expressions - overkill for basic keyword search
- Full-text search engines - unnecessary for in-memory application
- Exact matching only - too restrictive for user experience

## Decision: Filter Pipeline Order
**Rationale**: Applying filters in the sequence of search → filter → sort ensures that operations build upon each other logically. Search narrows the initial set, filters refine it further, and sorting arranges the final results.
**Alternatives considered**:
- Sort first then filter - less efficient
- Parallel application - complex to implement and debug
- Different ordering - could lead to unexpected results

## Decision: Sorting Algorithm
**Rationale**: Using Python's built-in `sorted()` function with custom key functions provides efficient and stable sorting. Priority sorting uses a mapping dictionary for clear ordering (high > medium > low).
**Alternatives considered**:
- Custom sorting algorithms - unnecessary complexity
- Multiple separate sort functions - less maintainable
- Sorting during data storage - not suitable for dynamic sorting needs

## Technical Implementation Notes

### Priority Comparison
- High → 0, Medium → 1, Low → 2 for sorting purposes
- Custom comparison function handles priority ordering

### Tag Management
- Empty tag list as default for new tasks
- Validation prevents duplicate tags per task
- Case-insensitive tag operations for better UX

### Search Efficiency
- Simple linear search through all tasks
- Suitable for in-memory implementation with reasonable task counts
- O(n) complexity where n is the number of tasks

### CLI Command Design
- Extend existing command patterns with new options
- Maintain backward compatibility with existing commands
- Use consistent naming conventions with existing codebase