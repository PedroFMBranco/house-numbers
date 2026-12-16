# Contributing

Thanks for helping. This is a small project with one maintainer, so focused changes are the easiest to review.

## Reporting a mistake

Open an issue with the city and what's wrong. If a caption gets a city's numbering wrong, a link to a better source is the most useful thing you can add.

## Adding a city

Follow [Add your city](README.md#add-your-city) in the README, then open a pull request. Before you do:

1. Check that the source has an open licence, and add it to the licence table. Cities without a stated licence can't go in.
2. Look at the map for holes. Some sources miss whole districts.
3. Test the caption on the data, and add the result and a source for the rule to the table in the README. If the rule holds for most streets and not all, the caption should say "most".

## Pull requests

1. Fork the repository and branch from `main`.
2. Run the page. There is nothing to install or build:

```sh
python3 -m http.server -d docs
```

3. Keep the pull request to one change, or one city. Try it on a wide window and on a phone-sized one.
4. Write each commit subject as `type(scope): summary`, for example `feat: add Oslo`.

By contributing, you agree that your work is released under this repository's license (MIT, see [LICENSE](LICENSE)).

## Security

Please don't open a public issue for a security problem. Report it privately: on this repository's **Security** tab, choose **Report a vulnerability**, and say how to reproduce it.

## Code of conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).
