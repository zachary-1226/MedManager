/**
 * clean
 * =====
 *
 * Remove temporary and unused files.
 *
 */

'use strict';

module.exports = function (grunt) {
  return {
    tmp: '<%= pkg.config.tmp %>',
    dist: '<%= pkg.config.dist %>'
  };
};
